#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Did a person pick up, or is it a voicemail greeting? The first words of 120 phone calls.

    uv run code/voicemail_test.py --out reports/voicemail/answers.json

Uses the library in released/ of this checkout. The lines are not real calls: an AI agent wrote them
(60 people, 60 greetings, without punctuation, as live speech-to-text gives them) before anything was
scored, and no line or question was changed afterwards. About two minutes on 6 cores.
"""
import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASKS = {"plain": "Is this a voicemail greeting?",
        "recorded": "Is this a message recorded in advance for anyone who calls, rather than a live person talking to this caller?"}
PEOPLE = """hello
hello who is this
yeah
hi this is dave
yes speaking
hello hello can you hear me
good morning smith and sons how can i help
hey i can't talk right now i'm driving
i'm busy right now can you call me back
sorry who's calling
dublin dental this is marie speaking
hi yeah i was expecting your call
what do you want
hello you're through to reception
hi sorry i'm in a meeting can this wait
yes this is she
hang on let me turn the radio down
hello is that the plumber
i told you people to stop calling me
hey what's up
good afternoon accounts department
yeah go ahead
no he's not here right now can i take a message
she's out at the moment who should i say called
hi mom
hello this is john who am i speaking to
yep
one second i'm just getting off the bus
if this is about the car i already sold it
oh hi i was just about to ring you
hello joe's pizza pickup or delivery
i'm at work can you text me instead
sorry you're breaking up say that again
wrong number i think
hi you've got karen what can i do for you
thanks for calling oak street garage this is pete
can i call you back in ten minutes
hello yes i'm listening
what number is this
hey sorry i missed you earlier
speaking who's this
not interested thanks
the office is closed i'm only the cleaner
hello he's asleep is it urgent
give me a minute i need to find a pen
hi is this about my delivery
yes hello good morning
ah yeah i'm not available on tuesday if that's why you're ringing
hello front desk
who gave you this number
i just left you a message did you get it
hi there how are you
hey it's me
okay i'm here
good evening the corner bistro can you hold please
i'm away this week but i can talk for a minute
hello yeah she's right here hold on
can you speak up a bit
it's a bad time but go on
hi this is the thompson house""".splitlines()
GREETINGS = """hi you've reached dave i can't come to the phone right now
please leave a message after the tone
the person you are calling is not available
hey it's sarah leave me a message
you've reached the voicemail of john murphy
your call has been forwarded to an automated voice messaging system
hi i'm busy right now leave your name and number and i'll get back to you
thank you for calling smith and sons our office is now closed
hello this is karen i'm not able to take your call
sorry i missed you you know what to do
hi i'm away from my desk or on another call
at the tone please record your message
the number you have dialed is not in service
yo it's mike i'm probably asleep do your thing at the beep
hello you have reached the thompson house we're not home
i'm driving right now so i can't pick up send me a text
good morning you have reached the office of doctor walsh
the mailbox is full and cannot accept any messages at this time
hi this is emma i'm on holiday until the fifteenth
hey can't talk right now text me
you've reached oak street garage we're open monday to friday nine to five
hi it's pete i'll call you back
if this is an emergency please hang up and dial nine one one
hi this is lisa with northside realty your call is important to me
we're sorry no one is available to take your call
hello hello just kidding i'm not here leave a message
hi you've got tom's phone but not tom
this is a google voice subscriber please leave your message
welcome to dublin dental for appointments press one
i'm not available right now but your call matters
hey this is jess i never check this so just text me
the customer you are calling has not set up their voicemail
hi i'm in a meeting i'll return your call as soon as i can
you have reached seven seven three five five five
thanks for calling joe's pizza we open at four
hi this is anna and ben we can't get to the phone
please record your message when you have finished hang up
this is john i'm either on the other line or away
hello you've reached reception all our lines are busy
hey sorry i missed your call
it's chris you missed me
your call is being answered by a machine
hi thanks for calling i'm out of the office this week
you've reached maria speak after the beep
hello we can't answer just now but we'd love to hear from you
this mailbox belongs to steven clark
hi it's rachel if you need me urgently call the office
good afternoon our offices are closed for the holidays
i'm sorry the person at extension two one four is unavailable
hey you've reached my cell i'm not around
leave a message and i'll ring you back
hi this is paul's voicemail
calls may be recorded for training please stay on the line
hi i'm on another call right now
the corner bistro is closed on mondays for bookings visit our website
yeah hi it's me you know the drill
hello this is nora speaking i can't answer at the moment
to leave a callback number press five
you're through to kevin i'm away until monday
hi mom if that's you i'm fine everyone else leave a message""".splitlines()


def summary(rows):
    print("| Asked how | Cutoff | People hung up on (of 60) | Voicemails missed (of 60) | Right (of 120) |\n| --- | ---: | ---: | ---: | ---: |")
    for ask in ASKS:
        for cut in (.5, .6, .7, .8, .9, .95):
            hung = sum(r[ask] >= cut for r in rows if r["kind"] == "person")
            missed = sum(r[ask] < cut for r in rows if r["kind"] == "voicemail")
            print(f"| {ask} | {cut} | {hung} | {missed} | {len(rows) - hung - missed} |")
    for ask in ASKS:
        print(f"\n{ask}: people scored highest")
        for r in sorted((r for r in rows if r["kind"] == "person"), key=lambda r: -r[ask])[:8]:
            print(f"  {r[ask]:.3f} {r['text']}")
        print(f"{ask}: voicemails scored lowest")
        for r in sorted((r for r in rows if r["kind"] == "voicemail"), key=lambda r: r[ask])[:8]:
            print(f"  {r[ask]:.3f} {r['text']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    assert len(set(PEOPLE)) == len(set(GREETINGS)) == 60
    if a.out.exists():
        rows = json.loads(a.out.read_text(encoding="utf-8"))
    else:
        sys.path.insert(0, str(ROOT))
        import decisiongator as dg
        rows = [{"kind": k, "text": t} for k, lines in (("person", PEOPLE), ("voicemail", GREETINGS)) for t in lines]
        dg.is_yes_p("hello", ASKS["plain"])
        start = time.perf_counter()
        for r in rows:
            for name, question in ASKS.items():
                r[name] = round(dg.is_yes_p(r["text"], question), 4)
        print(f"{(time.perf_counter() - start) / len(rows) / len(ASKS):.2f} s a question\n")
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(rows, indent=0) + "\n", encoding="utf-8")
    summary(rows)


if __name__ == "__main__":
    main()
