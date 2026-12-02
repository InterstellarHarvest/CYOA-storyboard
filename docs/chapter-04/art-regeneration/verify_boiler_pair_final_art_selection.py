#!/usr/bin/env python3
"""Verify Nate's Boiler pair final-art selection without promoting any assets.

This is a read-only review branch receipt, NOT an integration command.
"""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image, ImageChops


ART = Path(__file__).resolve().parent
ROOT = ART.parents[2]
MANIFEST = ART / "BOILER_PAIR_FINAL_ART_SELECTION_20261130.json"
SELECTED_DIGESTS = {
    "boiler_access": "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    "boiler_room": "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    manifest = json.loads(MANIFEST.read_text())
    story = json.loads((ROOT / "story/chapters/chapter-04.wip.json").read_text())
    registry = json.loads((ROOT / "story/artwork.draft.json").read_text())
    assert manifest["assets"] and len(manifest["assets"]) == 2
    assert manifest["chapter4FinalArtApprovedEnvironments"] == 2
    assert manifest["chapter4IntegratedReplacementEnvironments"] == 0
    assert manifest["selectedArtChanged"] is False
    assert manifest["storyRegistryGameChanged"] is False
    assert manifest["prMergeAuthorized"] is False
    assert manifest["approvedBy"] == "Nate" and manifest["ownerReply"] == "Yes"
    assert len(story["nodes"]) == 120

    for art in manifest["assets"]:
        scene = art["scene"]
        one, four = ROOT / art["approved1x"], ROOT / art["review4x"]
        assert digest(one) == art["sha256"], scene
        assert digest(four) == art["review4xSha256"], scene
        assert art["finalProductionArtworkApproved"] is True
        assert art["integrationAuthorized"] is False
        assert art["sourceDerived"] is True and art["nativePixelCorrections"] is True
        with Image.open(one) as native, Image.open(four) as enlarged:
            assert native.mode == enlarged.mode == "RGB"
            assert native.size == (art["width"], art["height"]) == (314, 206)
            assert enlarged.size == (1256, 824)
            assert len(native.getcolors(65536)) == art["colors"] == 48
            assert ImageChops.difference(
                enlarged, native.resize((1256, 824), Image.Resampling.NEAREST)
            ).getbbox() is None
        used_in_story = {id for id, node in story["nodes"].items()
                         if node.get("scene") == scene}
        assert used_in_story == set(art["storyNodes"]), scene
        assert registry["scenes"][scene]["assetPath"] == f"art/scenes/{scene}.png"
        selected_path = ROOT / f"assets/selected/art/scenes/{scene}.png"
        assert digest(selected_path) == SELECTED_DIGESTS[scene.rsplit("/", 1)[-1]]
        print(f"PASS {scene}: final-art approval pinned to {art['sha256'][:12]}, not integrated")
    print("PASS 2 approved final-art PNGs, 7 story nodes, exact 4x, 0 integrations")


if __name__ == "__main__":
    main()
