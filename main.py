"""Write the competition entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = (
    "Black Opium-inspired ledger — 10.00g concentrate, 20% parfum, 50.00g batch (original DIY, not the proprietary formula)\nWeigh: black coffee absolute 2.40g; vanilla absolute 2.20g; patchouli oil 1.20g; cedarwood oil 1.20g; jasmine absolute 1.10g; pear accord 0.80g; orange blossom absolute 0.70g; pink pepper oil 0.40g.\n"
    "Mix: base first — patchouli, cedar, vanilla, then coffee, stirred 2 min so the bitter coffee leads the vanilla; fold in jasmine and orange blossom; add pear and pink pepper last for the bright top. Add 40.00g perfumer's alcohol in 3 pours, stirring between each.\nMacerate sealed, dark and cool, 14 days, shaking 10 seconds daily for the first 7; rest 7 more days to cure, then decant off any sediment.\nPatch-test one drop inside the elbow, wait 24 hours, stop if red or itchy; keep from eyes, flames and broken skin. Rest 48h after decanting; wear 2 sprays max — coffee and patchouli project hard."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
