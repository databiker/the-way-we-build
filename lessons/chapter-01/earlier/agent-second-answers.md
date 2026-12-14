## Application

The reply shows the heading I asked for. The agent tried to open `Forms/cover.txt` and couldn’t find it. There’s no evidence that it saw the old heading or saved a change.

I’d have it list the files in `Forms`. If it sees one likely match, it should open that file and check for “Old forms”. If two files look equally likely, it should ask me which one I meant. If the folder itself can’t be found, it should check whether it started in the folder that contains `Forms`.

Once it confirms the file and heading, it can make the edit if it has an editing tool and permission. I’d compare the saved file with the original to verify that the heading changed to “Order forms”.

I used “What happens when the first try fails?”, especially the paragraphs about starting one level up, listing the folder after a failed read, and comparing the saved file with the original. I used no outside knowledge.

## Changed condition

The agent found `Forms/cover.txt` and confirmed that it still says “Old forms”. It should now replace that heading with “Order forms” and save the file. It needs a tool that can edit the file and permission to use it.

I’d reopen the saved `Forms/cover.txt` and compare it with the original. The heading should now read “Order forms” and everything else should be unchanged.

I used the last two paragraphs before the closing question in “What happens when the first try fails?” They explain what an edit requires and why a successful read alone doesn’t confirm an edit. I used no outside knowledge.
