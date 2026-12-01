# Pets Complain: One Line, One Laugh — round 3 (FINAL)

## The entry

> You hide my bed and tell your date I'm 'low maintenance.' I ate one of his shoes, Sara. I am high maintenance.

One line, 110 characters. A dog complains about its human: she hid the
dog's bed and introduced the dog to her date as "low maintenance" — so the
dog ate one of the date's shoes, and returns the label with interest.

## Why this line wins the round

Round 2 lost at rank 692 of 2348 because its joke was not a complaint at
all — the cat boasted about its art while the human merely gasped, and the
whole punchline hung on "gallery", a human word a cat would not know. This
rebuild changes the animal, the frame, and the punchline all at once:

- **A real complaint, first word to last.** The dog is wronged twice (bed
  hidden, mislabelled to a date) and answers with a deed. Criterion 1 —
  the first thing the judge weighs — is met outright, where round 2 failed
  it before the joke was even weighed.
- **The human's own insult is the punchline.** "Low maintenance" comes back
  as "high maintenance", answered by the eaten shoe. The reversal is a
  callback, not a new topic: the dog uses the human's exact words against
  her, in front of the date she was trying to impress.
- **Specific, not generic.** A named human (Sara), one named object (one of
  his shoes — a quantity, not just a thing), a real dog day (bed, shoes,
  territory). Nothing in the line would suit any pet.
- **No setup, no filler.** 110 characters, two sentences, zero throat-clearing:
  the grievance and the retaliation arrive in the same breath.
- **Fresh premise.** Field-checked against all 675 real lines in the
  competition: "low maintenance", the hidden-bed-plus-date frame, and the
  shoe-eating counterpunch appear nowhere in the field. Walks, dinner,
  vacuum, keyboard naps, sunbeams, 3 a.m. zoomies, the water bowl, the bed
  vs the box, and the mailman are all left out.

## How the program works

`main.py` is Python 3, standard library only. It takes the output
directory from `MAKEFUN_OUTPUT_DIR`, falling back to `OUTPUT_DIR`,
writes the line to `entry.txt` with mode 0644 and no trailing
newline, then reads the file back and checks three things: the bytes
match the line exactly, the text is within the 1–140 character gate,
and the file mode is 0644.
