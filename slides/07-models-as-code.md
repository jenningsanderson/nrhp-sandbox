## Models as code

We keep the script, not the model:

```python
EAVE = 12.4
b.walls(EAVE)
band(b, 4.15, 4.45, 'trim', 0.13)    # string courses
band(b, 8.25, 8.55, 'trim', 0.13)
band(b, 11.7, 12.4, 'accent', 0.22)  # bold cornice
b.flat_roof(EAVE)
```

A script can be read, reviewed, corrected and rerun.

Note:
Lightly tidied from the Grand Union Hotel's sculpt.py. The whole script is about 50 lines.
