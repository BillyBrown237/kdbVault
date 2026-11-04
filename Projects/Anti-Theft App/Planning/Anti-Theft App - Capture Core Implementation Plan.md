---
type: plan
project: "[[Anti-Theft App]]"
status: approved
execution: subagent-driven
created: 2026-10-29
approved: 2026-10-29
tags: [anti-theft, plan, capture]
---
# Capture Core Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the Android capture core: detect failed unlocks, take 3 silent photos over the lock screen, read location, and record every event encrypted on the phone, ready for the upload queue.

**Architecture:** Four units from the spec (UnlockWatcher → CaptureLauncher → CaptureActivity → EventRecorder). Android glue (receiver, activity, CameraX, Fused Location, Keystore) is kept thin; the decisions live in plain Kotlin classes (`FailureCounter`, `CaptureLauncher`, `CaptureSession`, `EventRecorder`) tested on the JVM with fakes and virtual time.

**Tech Stack:** Kotlin, Jetpack Compose, Hilt, Room, DataStore (Preferences), CameraX, Google Play services Location, kotlinx-coroutines-test, JUnit 4 + kotlin.test, AndroidX Test.

**Status:** approved 2026-10-29 · **Execution:** subagent-driven (superpowers:subagent-driven-development), starting January 2027 on the MacBook.

**Spec:** [[Anti-Theft App - Capture Core Spec]] (`Projects/Anti-Theft App/Technical/Anti-Theft App - Capture Core Spec.md`)

## Global Constraints

- minSdk 27 (Android 8.1); targetSdk = the level Google Play requires at submission time.
- Package `com.kdb.antitheft` (rename when the product name is decided).
- Constants, exactly: `DEFAULT_CAPTURE_THRESHOLD = 2`, `MIN_CAPTURE_THRESHOLD = 1`, `MAX_CAPTURE_THRESHOLD = 5`, `CAPTURE_COOLDOWN = 30 s`, `PHOTOS_PER_EVENT = 3`, `PHOTO_INTERVAL = 500 ms`, `LOCATION_TIMEOUT = 5 s`, `CAPTURE_HARD_LIMIT = 5 s`, `MIN_FREE_STORAGE = 50 MB`, `THUMBNAIL_MAX_EDGE = 256 px`.
- Event IDs are UUIDs generated on the phone.
- Photos are never written to disk unencrypted (Android Keystore, AES-GCM).
- No visible UI, shutter sound or flash during capture; the capture activity must not take touches.
- Only foreground camera and location permissions; no background location.
- Explicit access modifiers on every declaration; named constants, no magic values; code sectioned with `// region` comments.
- Upload, account, onboarding and health-check UI are out of scope; `UploadQueue` is an interface with a logging stub.

## Review Focus

1. **Failures before the first unlock after a reboot (Direct Boot).** Credential-encrypted storage (default DataStore, Room, files) is unavailable until the owner first unlocks; a thief who reboots then guesses PINs must still be captured. → Counter, database and photo files live in device-protected storage; receiver and capture activity are `directBootAware`. Tests in Tasks 2, 3 and 10.
2. **System clock changed** (thief changes date/time or time zone mid-sequence) must not block captures forever or fire extra ones. → Cooldown uses a monotonic clock (`SystemClock.elapsedRealtime`). Test in Task 3.
3. **Reboot in the middle of a failure sequence:** the count must survive. Test in Task 3.
4. **Owner lowers the threshold** while failures are already above it: the next failure captures. Test in Task 3.
5. **Location services switched off** (permission granted, GPS/network off): event saved with `LocationStatus.NONE`, capture not delayed beyond `LOCATION_TIMEOUT`. Test in Task 6.

## File Structure

```
app/src/main/java/com/kdb/antitheft/
  capture/CaptureConstants.kt          constants (Task 1)
  capture/model/                       CaptureRequest, CaptureResult, CapturedLocation, LaunchPath (Task 1)
  data/                                EventState, PhotoStatus, LocationStatus (Task 1); EventEntity, EventPhotoEntity, EventDao, AppDatabase, StorageContext (Task 2)
  capture/trigger/                     MonotonicClock, CounterStore, CaptureSettings, FailureCounter (Task 3)
  capture/record/                      EncryptedPhotoStore, KeystorePhotoStore, ThumbnailMaker (Task 4)
  capture/record/                      StorageInfo, UploadQueue, LoggingUploadQueue, EventRecorder (Task 5)
  capture/session/                     PhotoTaker, LocationReader, CaptureSession (Task 6)
  capture/session/                     CameraXPhotoTaker, FusedLocationReader, CaptureActivity (Task 7)
  capture/launch/                      PermissionState, CaptureNotifier, CaptureLauncher (Task 8)
  capture/trigger/UnlockWatcher.kt     DeviceAdminReceiver (Task 9)
app/src/main/res/xml/device_admin.xml  watch-login policy only (Task 9)
app/src/debug/java/com/kdb/antitheft/debug/DebugTriggerActivity.kt (Task 9)
app/src/test/...                       JVM tests per class
app/src/androidTest/...                EventDaoTest, KeystorePhotoStoreTest, CameraXPhotoTakerTest
```

---

### Task 1: Project, constants, status enums and capture models

**Files:**
- Create: Android project (Empty Compose Activity template), `capture/CaptureConstants.kt`, `capture/model/*.kt`, `data/EventState.kt`, `data/PhotoStatus.kt`, `data/LocationStatus.kt`
- Test: `app/src/test/.../capture/CaptureConstantsTest.kt`

**Interfaces:**
- Produces: `public object CaptureConstants` with the ten constants (durations as `kotlin.time.Duration`, sizes as `Long` bytes / `Int` px) · `public data class CaptureRequest(failureCount: Int, requestedAtMillis: Long)` (monotonic ms) · `public data class CapturedLocation(latitude: Double, longitude: Double, accuracyMeters: Float, ageSeconds: Long)` · `public enum class LaunchPath { OVERLAY_ACTIVITY, FULL_SCREEN_NOTIFICATION, NONE }` · `public data class CaptureResult(request, photos: List<ByteArray>, photoStatus: PhotoStatus, location: CapturedLocation?, locationStatus: LocationStatus)` · enums exactly as spec section 6b: `EventState { CAPTURING, RECORDED, PARTIAL }`, `PhotoStatus { OK, PARTIAL, CAMERA_UNAVAILABLE, CAPTURE_BLOCKED, LOW_STORAGE, ENCRYPTION_FAILED, TIMED_OUT }`, `LocationStatus { FRESH, LAST_KNOWN, NONE, NO_PERMISSION }`

- [ ] **Step 1:** Create the project with minSdk 27, Kotlin, Compose; add dependencies: Hilt, Room (+ KSP), DataStore Preferences, CameraX (core, camera2, lifecycle), play-services-location, kotlinx-coroutines-test, kotlin-test, AndroidX Test (runner, ext-junit). `git init`, add `.gitignore`.
- [ ] **Step 2: Write the failing test**

```kotlin
@Test public fun constants_match_spec() {
    assertEquals(2, CaptureConstants.DEFAULT_CAPTURE_THRESHOLD)
    assertEquals(1, CaptureConstants.MIN_CAPTURE_THRESHOLD)
    assertEquals(5, CaptureConstants.MAX_CAPTURE_THRESHOLD)
    assertEquals(30.seconds, CaptureConstants.CAPTURE_COOLDOWN)
    assertEquals(3, CaptureConstants.PHOTOS_PER_EVENT)
    assertEquals(500.milliseconds, CaptureConstants.PHOTO_INTERVAL)
    assertEquals(5.seconds, CaptureConstants.LOCATION_TIMEOUT)
    assertEquals(5.seconds, CaptureConstants.CAPTURE_HARD_LIMIT)
    assertEquals(50L * 1024 * 1024, CaptureConstants.MIN_FREE_STORAGE_BYTES)
    assertEquals(256, CaptureConstants.THUMBNAIL_MAX_EDGE_PX)
}
```

- [ ] **Step 3:** Run `./gradlew testDebugUnitTest --tests "*CaptureConstantsTest"` — expected FAIL (unresolved `CaptureConstants`).
- [ ] **Step 4:** Implement `CaptureConstants`, the three enums and the model classes listed above.
- [ ] **Step 5:** Run the same command — expected PASS. Run `./gradlew assembleDebug` — expected BUILD SUCCESSFUL.
- [ ] **Step 6:** Commit `chore: project setup, capture constants and models`.

### Task 2: Event storage (Room, device-protected)

**Files:**
- Create: `data/EventEntity.kt`, `data/EventPhotoEntity.kt`, `data/EventDao.kt`, `data/AppDatabase.kt`, `data/StorageContext.kt`
- Test: `app/src/androidTest/.../data/EventDaoTest.kt`

**Interfaces:**
- Consumes: the three enums (Task 1).
- Produces: `EventEntity` with the spec's fields (`id: String` UUID primary key, `occurredAtEpochMillis`, `timeZone`, `failureCount`, `trigger`, `launchPath`, `photoStatus`, `photoCount`, `locationStatus`, nullable `latitude`/`longitude`/`accuracyMeters`/`locationAgeSeconds`, `batteryLevel`, `state`, `createdAtEpochMillis`) · `EventPhotoEntity(eventId, index, encryptedPath, isThumbnail)` · `EventDao`: `suspend fun insert(event)`, `suspend fun update(event)`, `suspend fun insertPhoto(photo)`, `suspend fun byId(id): EventEntity?`, `suspend fun inState(state): List<EventEntity>`, `suspend fun photosFor(eventId): List<EventPhotoEntity>` · `internal fun Context.deviceProtected(): Context` returning `createDeviceProtectedStorageContext()`.

- [ ] **Step 1: Write the failing tests** (in-memory DB built from a device-protected context)

```kotlin
@Test public fun insert_then_read_back_with_photos() // insert event + 3 photos + 1 thumbnail; byId returns it; photosFor returns 4, thumbnail flagged
@Test public fun inState_returns_only_capturing_events() // 2 CAPTURING, 1 RECORDED -> inState(CAPTURING).size == 2
@Test public fun nullable_location_round_trips() // latitude null, locationStatus NONE survives
@Test public fun database_file_is_in_device_protected_storage() // Review Focus 1: AppDatabase.create(context.deviceProtected()) -> DB file path starts with context.deviceProtected().dataDir
```

- [ ] **Step 2:** Run `./gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.kdb.antitheft.data.EventDaoTest` — expected FAIL (missing classes).
- [ ] **Step 3:** Implement the entities, DAO and `AppDatabase.create(context: Context): AppDatabase` (always called with `deviceProtected()`), with type converters for the enums.
- [ ] **Step 4:** Run the same command — expected PASS.
- [ ] **Step 5:** Commit `feat(data): event storage in device-protected Room database`.

### Task 3: FailureCounter

**Files:**
- Create: `capture/trigger/MonotonicClock.kt`, `capture/trigger/CounterStore.kt`, `capture/trigger/CaptureSettings.kt`, `capture/trigger/FailureCounter.kt`
- Test: `app/src/test/.../capture/trigger/FailureCounterTest.kt`

**Interfaces:**
- Consumes: `CaptureConstants`, `CaptureRequest` (Task 1).
- Produces: `public fun interface MonotonicClock { fun nowMillis(): Long }` (prod: `SystemClock.elapsedRealtime()`) · `internal interface CounterStore { suspend fun read(): CounterState; suspend fun write(state: CounterState) }` with `internal data class CounterState(count: Int, lastCaptureAtMillis: Long?)` (prod: Preferences DataStore on the device-protected context) · `internal interface CaptureSettings { suspend fun threshold(): Int }` (prod value clamped to 1..5, default 2) · `internal class FailureCounter(store, settings, clock)` with `suspend fun onFailure(): CaptureRequest?` and `suspend fun onSuccess()`.

- [ ] **Step 1: Write the failing tests** (fake store in memory, fake clock, fake settings)

```kotlin
@Test public fun first_failure_below_default_threshold_returns_null()           // threshold 2: onFailure() == null
@Test public fun second_failure_returns_request_with_count_2()                  // request.failureCount == 2
@Test public fun success_resets_count_and_cooldown()                             // F, S, F -> null
@Test public fun failures_within_cooldown_return_null()                          // F,F(capture at t=0), F at t=10s -> null
@Test public fun failure_after_cooldown_returns_request_with_running_count()    // ... F at t=31s -> request.failureCount == 4
@Test public fun fifteen_failures_in_one_minute_yield_at_most_two_requests()    // one per 30 s
@Test public fun threshold_out_of_range_is_clamped()                             // settings 0 -> 1, 9 -> 5
@Test public fun lowering_threshold_mid_sequence_captures_on_next_failure()     // Review Focus 4
@Test public fun count_survives_new_counter_instance_on_same_store()            // Review Focus 3 (reboot)
@Test public fun clock_jump_backwards_does_not_block_forever()                  // Review Focus 2: monotonic clock reset to 0 after reboot -> next failure past threshold captures
```

- [ ] **Step 2:** Run `./gradlew testDebugUnitTest --tests "*FailureCounterTest"` — expected FAIL.
- [ ] **Step 3:** Implement. Rule: capture when `count` first reaches `threshold`; afterwards only if `lastCaptureAtMillis == null` or `now - last >= CAPTURE_COOLDOWN` or `now < last` (monotonic clock reset by reboot).
- [ ] **Step 4:** Run the same command — expected PASS.
- [ ] **Step 5:** Commit `feat(trigger): failure counter with threshold and cooldown`.

### Task 4: Encrypted photo store and thumbnails

**Files:**
- Create: `capture/record/EncryptedPhotoStore.kt`, `capture/record/KeystorePhotoStore.kt`, `capture/record/ThumbnailMaker.kt`
- Test: `app/src/androidTest/.../capture/record/KeystorePhotoStoreTest.kt`, `app/src/test/.../capture/record/ThumbnailMakerTest.kt`

**Interfaces:**
- Produces: `internal interface EncryptedPhotoStore { fun write(eventId: String, name: String, jpeg: ByteArray): String /* path */ ; fun read(path: String): ByteArray; fun delete(path: String) }` throwing `PhotoEncryptionException` on any crypto failure · `KeystorePhotoStore(context)`: AES-256-GCM key in Android Keystore (alias `capture_photos`), random 12-byte IV prefixed to the file, files under the device-protected files dir · `internal class ThumbnailMaker { fun make(jpeg: ByteArray): ByteArray }` longest edge `THUMBNAIL_MAX_EDGE_PX`.

- [ ] **Step 1: Write the failing tests**

```kotlin
@Test public fun write_then_read_returns_same_bytes()
@Test public fun file_on_disk_is_not_the_plain_jpeg()          // bytes on disk != input; no JPEG magic FF D8 at offset 0
@Test public fun two_writes_of_same_bytes_produce_different_files() // fresh IV each time
@Test public fun tampered_file_throws_PhotoEncryptionException()
@Test public fun files_live_under_device_protected_storage()      // Review Focus 1
@Test public fun thumbnail_longest_edge_is_256()                  // ThumbnailMakerTest, 4000x3000 input -> 256x192
```

- [ ] **Step 2:** Run the androidTest class and `./gradlew testDebugUnitTest --tests "*ThumbnailMakerTest"` — expected FAIL.
- [ ] **Step 3:** Implement as specified above.
- [ ] **Step 4:** Run both — expected PASS.
- [ ] **Step 5:** Commit `feat(record): Keystore-encrypted photo store and thumbnails`.

### Task 5: EventRecorder

**Files:**
- Create: `capture/record/StorageInfo.kt`, `capture/record/UploadQueue.kt`, `capture/record/LoggingUploadQueue.kt`, `capture/record/EventRecorder.kt`
- Test: `app/src/test/.../capture/record/EventRecorderTest.kt`

**Interfaces:**
- Consumes: `EventDao` (Task 2), `EncryptedPhotoStore`, `ThumbnailMaker` (Task 4), `CaptureResult`, `CaptureRequest` (Task 1).
- Produces: `internal interface StorageInfo { fun freeBytes(): Long }` · `public interface UploadQueue { fun enqueue(eventId: String) }` (the delivery sub-project replaces `LoggingUploadQueue`) · `internal class EventRecorder(dao, store, thumbnails, storage, uploadQueue, idFactory: () -> String, wallClock: () -> Long)` with `suspend fun record(result: CaptureResult, launchPath: LaunchPath): String`, `suspend fun recordWithoutCapture(request: CaptureRequest, reason: PhotoStatus): String`, `suspend fun completeInterrupted()`.

- [ ] **Step 1: Write the failing tests** (fake DAO, fake store, fake storage, recording upload queue)

```kotlin
@Test public fun three_photos_saved_encrypted_plus_one_thumbnail_and_enqueued()  // 3 + 1 thumbnail, state RECORDED, photoStatus OK, enqueue(id) once
@Test public fun partial_photos_saved_with_PARTIAL_status()                       // 1 photo -> photoStatus PARTIAL, photoCount 1
@Test public fun low_storage_skips_photos_keeps_event()                           // freeBytes < 50 MB -> 0 photos, LOW_STORAGE, still enqueued
@Test public fun encryption_failure_discards_photos_keeps_event()                 // store throws -> 0 photo rows, ENCRYPTION_FAILED, no plaintext written
@Test public fun record_without_capture_uses_given_reason()                      // CAPTURE_BLOCKED, photoCount 0, enqueued
@Test public fun row_is_created_in_CAPTURING_before_photos_are_written()          // order check via fakes
@Test public fun complete_interrupted_marks_PARTIAL_and_enqueues()                // CAPTURING rows -> PARTIAL, each enqueued once
@Test public fun ids_are_uuids()                                                  // UUID.fromString(id) does not throw
```

- [ ] **Step 2:** Run `./gradlew testDebugUnitTest --tests "*EventRecorderTest"` — expected FAIL.
- [ ] **Step 3:** Implement per spec 5.4 and section 8. Report `ENCRYPTION_FAILED` to Crashlytics as a non-fatal through an injected `(Throwable) -> Unit` reporter (no Firebase dependency in this class).
- [ ] **Step 4:** Run the same command — expected PASS.
- [ ] **Step 5:** Commit `feat(record): event recorder with never-lose-an-event rules`.

### Task 6: CaptureSession

**Files:**
- Create: `capture/session/PhotoTaker.kt`, `capture/session/LocationReader.kt`, `capture/session/CaptureSession.kt`
- Test: `app/src/test/.../capture/session/CaptureSessionTest.kt`

**Interfaces:**
- Consumes: constants and models (Task 1).
- Produces: `internal interface PhotoTaker { suspend fun take(): ByteArray }` (throws `CameraUnavailableException`) · `internal interface LocationReader { fun hasPermission(): Boolean; suspend fun current(): CapturedLocation?; suspend fun lastKnown(): CapturedLocation? }` · `internal class CaptureSession(photoTaker, locationReader)` with `suspend fun run(request: CaptureRequest): CaptureResult` — photos and location in parallel, whole run bounded by `CAPTURE_HARD_LIMIT`.

- [ ] **Step 1: Write the failing tests** (`runTest` virtual time, fake taker and reader)

```kotlin
@Test public fun takes_three_photos_500ms_apart()              // capture timestamps 0, 500, 1000 ms; photoStatus OK
@Test public fun camera_failure_on_first_shot_gives_CAMERA_UNAVAILABLE()
@Test public fun one_failed_shot_of_three_gives_PARTIAL_with_two_photos()
@Test public fun fresh_location_within_5s_is_FRESH()
@Test public fun no_fresh_fix_falls_back_to_LAST_KNOWN()       // current() suspends past 5 s
@Test public fun location_services_off_gives_NONE_without_exceeding_5s() // Review Focus 5: current() and lastKnown() return null; run completes by 5 s
@Test public fun missing_permission_gives_NO_PERMISSION_and_skips_lookup()
@Test public fun hung_camera_is_cut_at_hard_limit_with_TIMED_OUT() // take() never returns -> result at 5 s, 0 photos, TIMED_OUT
```

- [ ] **Step 2:** Run `./gradlew testDebugUnitTest --tests "*CaptureSessionTest"` — expected FAIL.
- [ ] **Step 3:** Implement with `coroutineScope` + `async` for photos and location and `withTimeoutOrNull(CAPTURE_HARD_LIMIT)`; keep the photos already taken when the limit hits.
- [ ] **Step 4:** Run the same command — expected PASS.
- [ ] **Step 5:** Commit `feat(session): parallel photo and location capture with hard limit`.

### Task 7: CaptureActivity with CameraX and Fused Location

**Files:**
- Create: `capture/session/CameraXPhotoTaker.kt`, `capture/session/FusedLocationReader.kt`, `capture/session/CaptureActivity.kt`
- Modify: `AndroidManifest.xml` (activity: `showWhenLocked`, `turnScreenOn`, `directBootAware="true"`, transparent no-UI theme, `excludeFromRecents`, `noHistory`; permissions `CAMERA`, `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`)
- Test: `app/src/androidTest/.../capture/session/CameraXPhotoTakerTest.kt`

**Interfaces:**
- Consumes: `CaptureSession` (Task 6), `EventRecorder` (Task 5).
- Produces: `CaptureActivity` started with extras `EXTRA_FAILURE_COUNT: Int`, `EXTRA_REQUESTED_AT: Long`, `EXTRA_LAUNCH_PATH: String`; on start it adds `FLAG_NOT_TOUCHABLE` and `FLAG_NOT_FOCUSABLE`, runs `CaptureSession.run`, calls `EventRecorder.record`, then `finish()`.

- [ ] **Step 1: Write the failing test**

```kotlin
@Test public fun takes_three_jpeg_frames_from_front_camera() // on a real device: 3 calls to take() return non-empty arrays starting with FF D8
```

- [ ] **Step 2:** Run the androidTest class — expected FAIL.
- [ ] **Step 3:** Implement `CameraXPhotoTaker` (front `ImageCapture`, no `Preview`, flash off, bound to the activity lifecycle) and `FusedLocationReader` (`getCurrentLocation` with high accuracy priority; `lastLocation` for fallback). CameraX `takePicture` with an in-memory callback; no file output.
- [ ] **Step 3b:** Implement `CaptureActivity` as described in Interfaces.
- [ ] **Step 4:** Run the test — expected PASS. Manual check on one phone: from the debug trigger (Task 9), the screen shows nothing, the lock screen stays usable, no shutter sound.
- [ ] **Step 5:** Commit `feat(session): lock-screen capture activity with CameraX and fused location`.

### Task 8: CaptureLauncher

**Files:**
- Create: `capture/launch/PermissionState.kt`, `capture/launch/CaptureNotifier.kt`, `capture/launch/CaptureLauncher.kt`
- Modify: `AndroidManifest.xml` (`SYSTEM_ALERT_WINDOW`, `USE_FULL_SCREEN_INTENT`, `POST_NOTIFICATIONS`; high-importance notification channel `capture_fallback`)
- Test: `app/src/test/.../capture/launch/CaptureLauncherTest.kt`

**Interfaces:**
- Consumes: `CaptureRequest`, `LaunchPath` (Task 1), `EventRecorder.recordWithoutCapture` (Task 5), `CaptureActivity` extras (Task 7).
- Produces: `internal interface PermissionState { fun canDrawOverlays(): Boolean; fun canUseFullScreenIntent(): Boolean }` (prod: `Settings.canDrawOverlays`, `NotificationManager.canUseFullScreenIntent` on API 34+, `true` below) · `internal interface CaptureNotifier { fun startActivity(request: CaptureRequest); fun postFullScreen(request: CaptureRequest) }` · `internal class CaptureLauncher(permissions, notifier, recorder)` with `suspend fun launch(request: CaptureRequest): LaunchPath`.

- [ ] **Step 1: Write the failing tests**

```kotlin
@Test public fun overlay_granted_starts_activity()                       // OVERLAY_ACTIVITY, startActivity called once
@Test public fun no_overlay_but_full_screen_allowed_posts_notification() // FULL_SCREEN_NOTIFICATION
@Test public fun neither_records_CAPTURE_BLOCKED_event()                 // NONE, recordWithoutCapture(request, CAPTURE_BLOCKED)
@Test public fun overlay_preferred_when_both_granted()
```

- [ ] **Step 2:** Run `./gradlew testDebugUnitTest --tests "*CaptureLauncherTest"` — expected FAIL.
- [ ] **Step 3:** Implement launcher and the Android `CaptureNotifier` (notification with `setFullScreenIntent` to `CaptureActivity`, category `CATEGORY_ALARM`, cancelled when the activity starts).
- [ ] **Step 4:** Run the same command — expected PASS.
- [ ] **Step 5:** Commit `feat(launch): capture launcher with overlay path and full-screen fallback`.

### Task 9: UnlockWatcher, Device Admin and debug trigger

**Files:**
- Create: `capture/trigger/UnlockWatcher.kt`, `res/xml/device_admin.xml` (`<watch-login />` only), `app/src/debug/.../debug/DebugTriggerActivity.kt`
- Modify: `AndroidManifest.xml` (receiver with `BIND_DEVICE_ADMIN`, `directBootAware="true"`); `MainActivity` gains a button to request Device Admin activation (temporary until onboarding T17)
- Test: `app/src/test/.../capture/trigger/UnlockWatcherHandlerTest.kt`

**Interfaces:**
- Consumes: `FailureCounter` (Task 3), `CaptureLauncher` (Task 8).
- Produces: `internal class UnlockEventHandler(counter, launcher)` with `suspend fun failed()` and `suspend fun succeeded()`; `UnlockWatcher` calls it via `goAsync()`. `DebugTriggerActivity` calls `UnlockEventHandler.failed()` (later the self-test, T5).

- [ ] **Step 1: Write the failing tests**

```kotlin
@Test public fun failed_without_request_does_not_launch()
@Test public fun failed_with_request_launches_once()
@Test public fun succeeded_resets_counter()
```

- [ ] **Step 2:** Run `./gradlew testDebugUnitTest --tests "*UnlockWatcherHandlerTest"` — expected FAIL.
- [ ] **Step 3:** Implement handler, receiver (`goAsync()` + coroutine, finishing the pending result), `device_admin.xml`, manifest entries, debug trigger screen with a "Simulate failed unlock" button.
- [ ] **Step 4:** Run the same command — expected PASS. Manual: activate Device Admin, lock the phone, enter 2 wrong PINs → one `RECORDED` event in the database (check with Android Studio Database Inspector).
- [ ] **Step 5:** Commit `feat(trigger): device admin unlock watcher and debug trigger`.

### Task 10: Device-matrix run (prototype acceptance)

**Files:**
- Modify (vault): `Planning/Anti-Theft App - Capture Prototype Plan.md` (Results, Decision), `QA/Anti-Theft App - QA Test Plan.md` (Device results)

- [ ] **Step 1:** On each matrix phone, run QA cases TC-01 to TC-05, TC-13 and TC-15; fill the device matrix columns (Detection, Path 1, Path 2, Usable photos, After reboot, App swiped away).
- [ ] **Step 2 (Review Focus 1):** Reboot, do not unlock, enter 2 wrong PINs, then unlock → an event exists with photos. Record per phone.
- [ ] **Step 3:** Run `completeInterrupted()` check: kill the app process during a capture (`adb shell am kill com.kdb.antitheft`) → on next start the event is `PARTIAL` and enqueued.
- [ ] **Step 4:** Write the go / adjust / no-go decision in the prototype plan; record any per-brand Remote Config tuning needed.
- [ ] **Step 5:** Commit any code fixes found; tag `capture-core-prototype`.
