# Google Calendar on Android

Draft for device evaluation. These flows have not been verified on a phone or emulator.

Use a test account with only LusorDemo scheduled tomorrow at 10 AM local time. Start each task in Schedule on Today. Run the tasks without guidance first, then repeat with these instructions using the same fixture. Record command timings separately from operator time.

Open with `phone open com.google.android.calendar` and inspect `phone snapshot -i`.
Use `phone tap <ref>` with a current snapshot reference. Refresh after navigation,
keyboard changes and dialogs. Stop if account selection or authentication is required.
Use a dedicated test calendar. Never include private event details in proof.

## Locate an event

1. From Schedule, locate Search in the toolbar or navigation menu. Tap it and verify that the search field has focus.
2. Run `phone type LusorDemo` and submit with the visible search action or `phone press enter`.
3. Open the matching result. Compare the full date and local start time with the fixture. If titles repeat, distinguish occurrences by date.
4. Return to Schedule with Back, checking the screen after each press. A dismissed keyboard alone does not indicate that search closed.

## Check tomorrow across a week boundary

1. Open the navigation drawer and select Week. Inspect the displayed dates before swiping.
2. If tomorrow is outside the visible week, advance one week and verify the new date range. Stop if the range is unchanged.
3. Inspect the event in tomorrow's column at 10 AM. Confirm the date and time in its details.
4. Return to the grid, select Today and restore Schedule. Verify today's date.

## Preview and discard a test event

1. Start with no existing LusorDraft event and no unsaved edits. Choose Create, then Event. Verify that the event editor is open.
2. Focus the title, use `phone type LusorDraft` and select tomorrow in the date picker. Verify the full date in the editor.
3. Close the editor without saving. Discard only this test draft. Stop if the prompt concerns another item. Never send invitations.
4. Search for LusorDraft. Require an explicit empty result after loading. Treat a network error or inaccessible results as inconclusive.
