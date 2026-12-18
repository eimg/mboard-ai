# Datasets

Keep a source card beside each proposed dataset. Include origin and revision,
rights, intended uses, collection or teacher settings, language and domain,
review status, split method, known gaps and a content checksum. For restricted
material publish only a safe summary. See [contribution rules](../CONTRIBUTING.md).

| Collection | First useful record |
| --- | --- |
| [Translation](translation/) | Source, candidate translation and meaning to preserve |
| [Conversational Burmese](conversational-burmese/) | Situation, register and natural variants |
| [Pronunciation](pronunciation/) | Context, pronunciation and accepted alternatives |
| [Speech recognition](speech-recognition/) | Consented utterance metadata and verbatim transcript |
| [Spelling corrections](spelling-corrections/) | Error, correction and unchanged control |
| [Mixed language](mixed-language/) | Burmese sentence with annotated English spans |
| [Names and places](names-and-places/) | Public place name and acceptable renderings |
| [Text normalization](text-normalization/) | Written expression and intended spoken form |

Assign a family ID before generating variants. Split by family first and by
speaker for speech. Deduplicate across collections. Exclude evaluation families
from training, prompts and model selection.
