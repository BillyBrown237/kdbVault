---
type: spec
project: "[[Anti-Theft App]]"
status: approved
version: 1.1
created: 2026-10-29
tags: [anti-theft, spec, capture]
---
# Anti-Theft App - Capture Core Spec

Design for the capture core of the Android app: detecting failed unlocks, taking silent photos over the lock screen, reading location, and recording the event safely on the phone. Agreed in the brainstorm of 2026-10-29.

Related: [[Anti-Theft App - Capture Core Implementation Plan]] · [[Anti-Theft App - PRD]] · [[Anti-Theft App - Technical Design]] · [[Anti-Theft App - Capture Prototype Plan]] · [[Anti-Theft App - QA Test Plan]]

## 1. Intent

- **Outcome:** every failed unlock above the owner's threshold produces a recorded event with photos, time and location, or with a clear reason why something is missing.
- **For whom:** phone owners in Cameroon on budget and mid-range Android phones (Tecno, Infinix, Itel, Samsung, Xiaomi).
- **Success:** the PRD acceptance criteria for [[AT-D1|D1]], [[AT-E1|E1]] and [[AT-E2|E2]] pass on every phone in the device matrix.
- **Constraint:** solo developer; this is the riskiest part of the product and is built and proven first, in January 2027.

## 2. Scope

**In scope:** [[AT-D1|D1]] failed-unlock detection · [[AT-E1|E1]] silent photos (with the light burst of [[AT-E4|E4]]) · [[AT-E2|E2]] location and time · local, encrypted recording of the event · handing the event ID to the upload queue.

**Out of scope (other sub-projects):** upload, retry and email ([[AT-A1|A1]], [[AT-A2|A2]], [[AT-A3|A3]]) · account ([[AT-A19|A19]]) · onboarding, health check and settings UI ([[AT-T17|T17]], [[AT-T4|T4]], [[AT-T18|T18]]) · intruder log UI ([[AT-E19|E19]]). This spec defines only the data and signals those parts consume.

## 3. Decisions this spec builds on

| Decision | Summary |
| --- | --- |
| [[AT-ADR-001 - Native Android app in Kotlin + Compose\|ADR-001]] | Native Kotlin + Jetpack Compose |
| [[AT-ADR-006 - Phone-generated event IDs\|ADR-006]] | Event IDs are UUIDs generated on the phone |
| [[AT-ADR-012 - Minimum Android 8.1\|ADR-012]] | Minimum Android 8.1 (API 27) |
| [[AT-ADR-013 - Capture launch path\|ADR-013]] | Lock-screen activity via "display over other apps"; full-screen notification fallback |
| [[AT-ADR-014 - Two to three photos per event\|ADR-014]] | 3 photos attempted per event, ~0.5 s apart |
| [[AT-ADR-015 - Thumbnail only after upload\|ADR-015]] | After upload, only an encrypted thumbnail stays on the phone |

## 4. Constants

| Name | Value | Meaning |
| --- | --- | --- |
| `DEFAULT_CAPTURE_THRESHOLD` | 2 | Failed attempts before the first capture (owner can set 1–5) |
| `MIN_CAPTURE_THRESHOLD` / `MAX_CAPTURE_THRESHOLD` | 1 / 5 | Allowed range |
| `CAPTURE_COOLDOWN` | 30 s | Minimum time between two captures while failures continue |
| `PHOTOS_PER_EVENT` | 3 | Shots attempted per event |
| `PHOTO_INTERVAL` | 500 ms | Time between shots |
| `LOCATION_TIMEOUT` | 5 s | Wait for a fresh location before falling back to the last known one |
| `CAPTURE_HARD_LIMIT` | 5 s | Capture screen is force-closed after this |
| `MIN_FREE_STORAGE` | 50 MB | Below this, photos are skipped |
| `THUMBNAIL_MAX_EDGE` | 256 px | Longest side of the stored thumbnail |

## 5. Components

Four units, each with one job and a narrow interface. Signatures are indicative.

### 5.1 UnlockWatcher

The `DeviceAdminReceiver`. Counts failures, resets on success, decides when to capture.

```kotlin
public class UnlockWatcher : DeviceAdminReceiver() {
    public override fun onPasswordFailed(context: Context, intent: Intent, user: UserHandle)
    public override fun onPasswordSucceeded(context: Context, intent: Intent, user: UserHandle)
}

internal class FailureCounter(
    private val store: CounterStore,   // DataStore-backed, survives process death
    private val settings: CaptureSettings,
    private val clock: MonotonicClock,
) {
    internal suspend fun onFailure(): CaptureRequest?   // non-null when a capture should start
    internal suspend fun onSuccess()                    // resets count and cooldown
}

public data class CaptureRequest(
    public val failureCount: Int,
    public val requestedAtMillis: Long,   // monotonic clock (elapsedRealtime), immune to date/time changes
)
```

Rule: return a `CaptureRequest` when the count first reaches the threshold; after that, on any further failure only if `CAPTURE_COOLDOWN` has passed since the last request. The count keeps rising until a successful unlock.

### 5.2 CaptureLauncher

Chooses how the capture runs.

```kotlin
internal class CaptureLauncher(
    private val permissions: PermissionState,
    private val notifier: CaptureNotifier,        // starts the activity or posts the full-screen notification
    private val recorder: EventRecorder,
) {
    internal suspend fun launch(request: CaptureRequest): LaunchPath
}

public enum class LaunchPath { OVERLAY_ACTIVITY, FULL_SCREEN_NOTIFICATION, NONE }
```

Order: "display over other apps" granted → start `CaptureActivity` · else full-screen notifications allowed → post the notification that opens `CaptureActivity` · else → `recorder.recordWithoutCapture(request, PhotoStatus.CAPTURE_BLOCKED)`.

### 5.3 CaptureActivity

Transparent, non-touchable activity shown over the lock screen (`setShowWhenLocked(true)`, `setTurnScreenOn(true)`, window flag `FLAG_NOT_TOUCHABLE`, no UI). The lock screen keeps working underneath.

1. Starts the `CAPTURE_HARD_LIMIT` timer.
2. In parallel: CameraX `ImageCapture` (front camera, no preview) takes `PHOTOS_PER_EVENT` shots `PHOTO_INTERVAL` apart, without shutter sound · Fused Location `getCurrentLocation` with `LOCATION_TIMEOUT`, else last known location.
3. Passes a `CaptureResult` to `EventRecorder` and finishes, or is force-finished at the hard limit with whatever it has.

```kotlin
public data class CaptureResult(
    public val request: CaptureRequest,
    public val photos: List<ByteArray>,          // 0..3 JPEG frames, in memory only
    public val photoStatus: PhotoStatus,
    public val location: CapturedLocation?,
    public val locationStatus: LocationStatus,
)
```

### 5.4 EventRecorder

Turns a capture into a stored event, then hands it to the upload queue.

```kotlin
internal class EventRecorder(
    private val dao: EventDao,                    // Room
    private val vault: EncryptedPhotoStore,       // Android Keystore, AES-GCM
    private val storage: StorageInfo,
    private val uploadQueue: UploadQueue,         // owned by the delivery sub-project
) {
    internal suspend fun record(result: CaptureResult, launchPath: LaunchPath): String   // returns the event UUID
    internal suspend fun recordWithoutCapture(request: CaptureRequest, reason: PhotoStatus): String
    internal suspend fun completeInterrupted()    // on app start: finish events left in CAPTURING
}
```

Steps: create the event row in state `CAPTURING` with a new UUID → encrypt and store each photo plus one thumbnail (`THUMBNAIL_MAX_EDGE`) → set statuses → state `RECORDED` → `uploadQueue.enqueue(eventId)`.

## 6. Storage location (Direct Boot)

After a reboot, the phone's normal app storage stays locked until the owner unlocks once, but a thief may reboot and then guess PINs. The failure counter, the Room database and the encrypted photo files therefore live in **device-protected storage** (`createDeviceProtectedStorageContext()`), and `UnlockWatcher` and `CaptureActivity` are `directBootAware`. Photos remain encrypted with the Keystore key. Verified on every matrix phone in the prototype.

## 6b. Data model (on the phone)

**Event** (Room): `id` (UUID) · `occurredAt` · `timeZone` · `failureCount` · `trigger` (`FAILED_UNLOCK`) · `launchPath` · `photoStatus` · `photoCount` · `locationStatus` · `latitude` · `longitude` · `accuracyMeters` · `locationAgeSeconds` · `batteryLevel` · `state` · `createdAt`.

**EventPhoto** (Room): `eventId` · `index` (0–2) · `encryptedPath` · `isThumbnail`.

| Enum | Values |
| --- | --- |
| `EventState` | `CAPTURING`, `RECORDED`, `PARTIAL` (finished after interruption) — upload states belong to the delivery sub-project |
| `PhotoStatus` | `OK`, `PARTIAL` (1–2 of 3), `CAMERA_UNAVAILABLE`, `CAPTURE_BLOCKED`, `LOW_STORAGE`, `ENCRYPTION_FAILED`, `TIMED_OUT` |
| `LocationStatus` | `FRESH`, `LAST_KNOWN`, `NONE`, `NO_PERMISSION` |

After a successful upload (delivery sub-project), full photos are deleted and the thumbnail stays.

## 7. Flow

```mermaid
sequenceDiagram
  participant LS as Lock screen
  participant W as UnlockWatcher
  participant L as CaptureLauncher
  participant A as CaptureActivity
  participant R as EventRecorder
  participant Q as Upload queue
  LS->>W: onPasswordFailed
  W->>W: count, threshold, cooldown
  W->>L: CaptureRequest
  alt overlay granted
    L->>A: start over lock screen
  else full-screen allowed
    L->>A: notification opens activity
  else neither
    L->>R: recordWithoutCapture(CAPTURE_BLOCKED)
  end
  par photos
    A->>A: 3 shots, 0.5 s apart
  and location
    A->>A: fresh fix (5 s) or last known
  end
  A->>R: CaptureResult
  R->>R: encrypt, store, thumbnail, RECORDED
  R->>Q: enqueue(eventId)
```

## 8. Error handling

Rule: an event is never lost. Every failure is recorded with a reason.

| Problem | Behaviour |
| --- | --- |
| Camera busy or errors | Save event, `CAMERA_UNAVAILABLE` |
| Overlay revoked and no full-screen permission | Save event, `CAPTURE_BLOCKED`; health check shows it red |
| Only 1–2 of 3 shots succeed | Save those, `PARTIAL` |
| No fresh location and no last known | Save, `LocationStatus.NONE` |
| Location permission missing | Save, `NO_PERMISSION` |
| Free storage below `MIN_FREE_STORAGE` | Skip photos, `LOW_STORAGE`; health check warns |
| Encryption fails | Discard photos (never stored unencrypted), `ENCRYPTION_FAILED`, non-fatal sent to Crashlytics |
| Capture screen reaches `CAPTURE_HARD_LIMIT` | Force-close, save what exists, `TIMED_OUT` if no photo |
| Process killed mid-capture | `completeInterrupted()` on next start sets `PARTIAL` and enqueues |

## 9. Testing

**JVM unit tests (every change):** `FailureCounter` (threshold, reset, cooldown with an injected clock) · `CaptureLauncher` (every permission combination) · `EventRecorder` (every row of section 8, with fake store, vault and storage).

**Instrumented tests (emulator / device):** Room DAO · Keystore encryption round trip · CameraX takes 3 frames on a real device.

**Manual (device matrix):** lock-screen behaviour on every phone in [[Anti-Theft App - Capture Prototype Plan]] using QA cases TC-01 to TC-05, TC-13 and TC-15 in [[Anti-Theft App - QA Test Plan]]. Firebase Test Lab cannot drive a real lock screen.

**Debug entry point:** a debug-build screen that calls `FailureCounter.onFailure()` and the launcher exactly as the receiver does. It later becomes the user-facing self-test [[AT-T5|T5]].

## 10. Acceptance

- With threshold 2, two wrong PINs → exactly one event; a correct PIN after one failure → none.
- 15 wrong PINs in one minute → at most one event per 30 s, failure count rising.
- Normal indoor light: at least one of 3 photos shows a recognisable face 40 cm from the screen, on every matrix phone.
- No shutter sound, flash or visible UI; the lock screen stays usable during capture.
- Works with the app swiped away and after a reboot.
- Every error row in section 8 produces a saved event with the stated status.
