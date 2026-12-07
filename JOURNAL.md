# Hackpad Journal

A 3-key media macropad built on the Seeed XIAO RP2040, running KMK firmware.

**Total time: 6 hours**

| Day | Date | What I worked on | Time |
|---|---|---|---|
| 1 | 11/10/2026 | Planning, schematic & PCB | 1.5 h |
| 2 | 12/10/2026 | Case design | 1.5 h |
| 3 | 13/10/2026 | Firmware, BOM & README | 1 h |
| 4 | 09/11/2026 | README fix + BOM.csv | 1 h |
| 5 | 07/12/2026 | Review fix: XIAO moved off SW1, new case | 1 h |

---

## Day 1 – 11/10/2026: Planning, schematic & PCB
**Time spent:** 1.5 hours

### What I did
- Decided to build a small media macropad: 3 keys, controlling volume and music
- Picked the **Seeed XIAO RP2040** because it's tiny, cheap, has USB-C and
  works with CircuitPython + KMK
- Drew the schematic in KiCad: XIAO RP2040, 3 MX switches, diodes
- Laid out the PCB around the XIAO footprint with the 3 switches in a row
- Added mounting holes for M3 screws so the PCB screws into the case
- Ran DRC and fixed the errors

<img width="1015" height="492" alt="image" src="https://github.com/user-attachments/assets/493e2647-9d09-40dc-bc78-762cf4e1a041" />
<img width="608" height="698" alt="image" src="https://github.com/user-attachments/assets/a3647489-39fa-47f9-a7d1-33540bec0660" />

---

## Day 2 – 12/10/2026: Case design
**Time spent:** 1.5 hours

### What I did
- Modelled the case in Fusion 360 around the PCB outline
- Two-part case: a **top plate** that holds the switches and a **bottom shell**
  that holds the PCB
- Added bosses for **M3 × 5 mm brass heat-set inserts** so the case can be
  opened and closed many times without stripping the plastic
- Added a cut-out for the XIAO's USB-C port
- Exported renders of the case and full macropad

### Decisions
| Decision | Why |
|---|---|
| Heat-set inserts instead of screwing into plastic | Stronger and reusable |
| 3 keys only | Covers volume + media without taking much desk space |
| DSA keycaps | Uniform profile, look clean on a small pad |

<img width="1398" height="868" alt="image" src="https://github.com/user-attachments/assets/87a658db-8d74-434c-b6cf-118dc318ca08" />

---

## Day 3 – 13/10/2026: Firmware, BOM & README
**Time spent:** 1 hour

### What I did
- Set up the firmware: **CircuitPython + KMK**
- Used KMK's **TapDance** module so each key has 2 functions (6 total):
  - Key 1: tap = mute, double-tap = play/pause
  - Key 2: tap = volume up, double-tap = next track
  - Key 3: tap = volume down, double-tap = previous track
- Set the double-tap window to 250 ms so it feels responsive without misfires
- Put together the BOM with AUD prices from AliExpress (≈ $46 total)
- Wrote the README with setup instructions, keymap and gallery

### What I learned
- How KMK's TapDance works and how to tune tap timing
- How to design a case around heat-set inserts

<img width="813" height="917" alt="image" src="https://github.com/user-attachments/assets/c1f22125-4093-462e-bb28-02b0096537a0" />

### Next steps
- [ ] Order the PCB and parts
- [ ] Print the case
- [ ] Assemble, flash and test

---

## Day 4 – 09/11/2026: README fix + BOM.csv
**Time spent:** 1 hour

### What I did
- Found that **README.md was empty** on GitHub. It got wiped in an earlier commit by accident
- Restored the full README from the last good version in the Git history
  (features, renders, PCB + schematic images, BOM, keymap and firmware setup)
- Added **BOM.csv** to the repo with the same parts as the README table:
  part, quantity, price (AUD), supplier and AliExpress link for each item (≈ $46 total)

<img width="861" height="903" alt="image" src="https://github.com/user-attachments/assets/a8ec4e77-5441-454a-b1ad-b638801c3b22" />

### Problems I solved
- The README was blank but still in the Git history, so nothing was lost:
  I copied it back from the commit before it was emptied

### Next steps
- [ ] Submit for review

---

## Day 5 – 07/12/2026: Review fix – XIAO moved off SW1
**Time spent:** 1 hour

### Review feedback
My design was checked by a Forge reviewer, who pointed out that the XIAO sat on the back of the PCB **directly behind SW1**.
With a through-hole XIAO the switch wouldn't sit right, and with SMD there's no room for
the switch's legs to come through the board.

### What I found
- Checked the PCB: the XIAO's centre was exactly on SW1's centre, so SW1's centre post,
  2 plastic pegs and 2 metal pins all went through the board where the XIAO sits
- The case also didn't fit the PCB: the inside was ~19 mm wide but the PCB is 27 mm,
  the corner screw posts overlapped the PCB corners, and there was no USB-C opening

### What I changed
**PCB**
- Moved the XIAO **above SW1** (still on the back), 0.9 mm clear of SW1's pins,
  with its USB-C facing the top edge of the board
- Made the board ~15 mm longer to fit it (27 × 79.3 mm)
- Put the 3 switches on an exact **19.05 mm** pitch (it was 19.75 / 19.0)
- Re-routed every track (1 via). Each switch still goes to the same pin:
  SW1 → D10, SW2 → D9, SW3 → D8, all to GND, so the schematic didn't change
- Checked clearances, holes and connections: nothing overlaps the XIAO now

**Case v2**
- New case built around the new PCB, same style as before (solid tray, 3 mm top plate,
  4 × M3 screws into heat-set inserts) and my name engraving kept
- PCB rests on 2 rails; USB-C opening at the XIAO end, big enough for the plug
- Plate thinned to 1.5 mm round each switch so the switch clips snap in
- Size: about 93 × 41 × 16 mm

<img width="421" height="1002" alt="image" src="https://github.com/user-attachments/assets/85a145e9-f2bb-4888-a11d-0a16baf0db92" />

### What I learned
- Always check what's on the **back** of the board under the switches: MX switches
  have a centre post and 4 legs that go right through the PCB
- Put the case and PCB together in CAD before submitting to catch fit problems

### Next steps
- [x] Run DRC in KiCad (0 errors, 0 unconnected) and regenerate the Gerbers
- [ ] Flash CircuitPython before closing the case (the XIAO's BOOT button faces the bottom)
- [ ] Resubmit for review

