"""Interactive Android evaluation for Lusor. Python 3.9+ and npm install -g phone-cli@0.7.2
Connect one test device. Use an empty Google Calendar test account with a single
event titled LusorDemo tomorrow at 10 AM. Start every task in Schedule on Today.
Run python lusor_calendar.py baseline then python lusor_calendar.py guided.
Review evidence locally before sharing. No screen contents are saved.
"""
import json, re, shutil, subprocess, sys, time
from pathlib import Path

tasks = [
    ("Find LusorDemo and verify its date and time, then return to Schedule.",
     "Open Search via the navigation drawer or toolbar. Focus the search field, type the fixture, submit and inspect the result. Back out to Schedule."),
    ("Find tomorrow in Week view, verify the event and return to Today in Schedule.",
     "Select Week from the drawer. Check the date range before advancing across a week boundary. Open the event, return, use Today and restore Schedule."),
    ("Preview an event for tomorrow, discard it and confirm no extra event exists.",
     "Select Create then Event. Enter LusorDraft and choose tomorrow. Close the editor and discard. Search for LusorDraft and verify zero results. Never save.")
]
allowed = r'open com.google.android.calendar|snapshot -i|tap e[0-9]+|press (back|enter)|scroll (up|down|left|right)|type Lusor(Demo|Draft)'
def step(phone, command):
    if not re.fullmatch(allowed, command):
        raise ValueError('Unsupported command')
    start = time.monotonic()
    try:
        code = subprocess.run([phone, *command.split()], timeout=60).returncode
    except subprocess.TimeoutExpired:
        code = 'timeout'
    return dict(command='phone '+command, status=code,
                ms=round(1000*(time.monotonic()-start)))

def main(mode):
    phone = shutil.which('phone')
    if not phone:
        sys.exit(__doc__)
    subprocess.run([phone,'devices'],check=True)
    if input('Exactly one ready test device with fixture? Type yes: ') != 'yes':
        return
    info = {k:input(k+' (no identifiers): ') for k in ['model or emulator','Android version','Calendar version']}
    print('Use these commands or enter pass / fail. Verify each outcome manually.')
    print(allowed)
    with Path(f'{mode}-{time.time_ns()}.jsonl').open('x',encoding='utf8') as out:
        for task,hint in tasks:
            print(task)
            if mode=='guided':
                print(hint,'Refresh snapshot -i after every transition. Tap only current refs. Stop on login or unexpected prompts.')
            input('Reset to starting state manually and press Enter.')
            steps=[]
            start=time.monotonic()
            while True:
                command=input('phone ').strip()
                if command in ('pass','fail'):
                    if command=='pass' and (len(steps)<2 or not any(s['status']==0 for s in steps)):
                        print('Complete the workflow first.')
                        continue
                    break
                try:
                    steps.append(step(phone,command))
                except ValueError as error:
                    print(error)
            elapsed=round(1000*(time.monotonic()-start))
            record=dict(mode=mode,device=info,task=task,result=command,steps=steps,
                        count=len(steps),cli_ms=sum(s['ms'] for s in steps),wall_ms=elapsed,
                        notes=input('Observed evidence, bugs and quirks (redact private data): '))
            print(json.dumps(record),file=out,flush=True)

if __name__=='__main__':
    if sys.argv[1:] not in (['baseline'],['guided']):
        sys.exit(__doc__)
    main(sys.argv[1])
