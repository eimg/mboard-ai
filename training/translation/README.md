# Translation adaptation

First reproduce the upstream tokenizer, direction tokens and decoder. Confirm
weight loading and padding masks on a tiny batch. Keep the architecture fixed
for the pilot; compare a small adapter with the unchanged baseline. Verify
merged outputs before testing mobile packaging.
