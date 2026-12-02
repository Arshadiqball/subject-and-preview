---
name: subject-and-preview
description: "Subject is at most 45 characters, preview is at most 90, and they are not the same. The subject uses a word from the topic. Use when writing an email subject, a preview text, or a newsletter subject."
license: MIT
---

# Subject and preview

Subject and preview differ. Both stay in length. The topic appears in the subject.

This is for People writing an email subject and the preview line beside it. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Name the topic in a few words.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "topic": "invoice due",
  "subject": "Invoice due Friday",
  "preview": "INV-104 is still open if you have a minute."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the subject and the preview with their lengths.

Ask: Ship it, or change it?
