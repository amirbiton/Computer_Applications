# Reconstructed Image-Generation Prompts

## Important notice

**The prompts in `reconstructed_image_generation_prompts.xlsx` are NOT the original prompts used in the experiment.**

The original prompts, the exact image-generation model version, the seed and all generation settings were **not retained** during the project. The prompts here were **reconstructed after the experiment** from visual evidence. They are plausible descriptions of the inserted objects, not historical records. They must not be cited as the prompts that were actually used. Every prompt in the workbook starts with the label `[RECONSTRUCTED PROMPT - not the original]`.

## What was reconstructed

One prompt for each of the nine objects that were inserted into COCO 2017 images:

| COCO ID | Object |
|---|---|
| 11527 | Broccoli |
| 167477 | Potted plant |
| 223462 | Clock |
| 291490 | Dog |
| 410102 | Teddy bear |
| 440810 | Cat |
| 474105 | Laptop |
| 546829 | Backpack |
| 94326 | Suitcase |

According to the project documentation, each object was generated individually with OpenAI ChatGPT Image Generation (not as part of a complete COCO scene), its background was removed with rembg 2.0.92 using BRIA-RMBG, and it was composited into the COCO image in Python (resizing, cropping, colour and brightness adjustment, artificial shadow). The prompts therefore describe the generation of the **isolated object only**.

## Methodology

1. **Locate the object.** The original and the modified image of each pair were compared pixel by pixel to find the region that changed, and that region was magnified.
2. **Describe it.** Category, colour, shape, pose, orientation and distinctive details were noted from the magnified crop.
3. **Write the prompt.** A prompt for generating that single object was written from the description.
4. **Cross-check the category.** The class and confidence that YOLO11n-seg assigned to the added object in the project results (`target_object_summary.csv`) was used as supporting evidence for the category only.
5. **Rate the confidence.** *High*: the object is large and clear enough to describe all main attributes. *Medium*: the category is clear, but some attributes (breed, species, fine detail) are uncertain. This rating expresses how well the prompt describes a visually similar object; it is not a confidence that the prompt equals the original.

## Assumptions and limitations

- **Background.** "Plain white background" is an assumption. The background-removal step suggests the objects were generated as isolated objects, but the actual background is unknown.
- **Style words** (for example "photorealistic") describe how the object looks in the modified image; they are not recovered settings.
- **Composition effects.** The Python composition step changed colour, brightness, size and shadow, so the generated object may originally have looked somewhat different.
- **Non-uniqueness.** Different prompts can yield similar objects. Running these prompts would not reproduce the original images.
- **Not recovered:** model version, seed, number of attempts, sampling or size settings, and any wording of the original prompts.
- **Low-detail cases.** The potted plant (167477) is very small and dark in the modified image, and the dog's breed (291490) is only approximated; both are rated Medium.

## Files

- `reconstructed_image_generation_prompts.xlsx` - sheet "Reconstructed Prompts" (one row per object, seven columns) and sheet "Method and Notes".
- `evidence_crops_contact_sheet.webp` - a 3 x 3 contact sheet with, for each of the nine COCO IDs, the same magnified crop of the original image (left) and of the modified image (right). It shows the region that differs between the two images and is the visual evidence used for the reconstruction. The crops are cut from the project's original and modified images, and they also contain parts of the original photographs around the objects. The sheet must be included together with the workbook in the submitted materials.
- `README_reconstructed_prompts.md` - this file.

## Suggested wording for the project report

"The original image-generation prompts were not retained. The prompts provided in the supplementary file were reconstructed after the experiment from visual inspection of the inserted objects and are not the prompts used in the experiment."
