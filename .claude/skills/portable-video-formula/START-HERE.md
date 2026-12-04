# Start here — portable video formula

**एक ही pack:** दो user-provided references—साँप और CO/अंगीठी—से निकला reusable image, motion, storytelling और CSV workflow। यह किसी दूसरे topic का तैयार video नहीं है।

## इसे नए workspace या दूसरे AI में कैसे इस्तेमाल करें

1. ZIP को सुरक्षित जगह download रखें। Extract/unzip करने पर एक `portable-video-formula` folder मिलेगा।
2. नए workspace/AI में **पूरे ZIP या extracted folder** को दें। `COPY-PASTE-PROMPT.txt` का text साथ भेजें और अपनी script/topic बताएं। AI से पहले `SKILL.md` पढ़ने के लिए कहें।
3. साफ़ बताएं: काम **scene CSV**, image prompts, images, animation या final video में से क्या है; भाषा, target length/platform, narration/voice और aspect/fps यदि तय हैं तो दें। जरूरी चीज़ न हो तो AI से सही सवाल या साफ़ labelled assumption लें।
4. यदि उस platform में `SKILL.md` import/install का feature है, उसी platform के निर्देशों के अनुसार **पूरा folder** install करें। बिना import के अपने आप याद/activate होने की गारंटी नहीं। अगर ZIP/folder नहीं पढ़ता, extract करके `SKILL.md`, `guides/` और जरूरत के CSV/images अलग upload करें, या `SKILL.md` का text paste करें।
5. नए काम के लिए **नई project folder/copies** बनें। इस pack, original references और पुराने approved videos को overwrite/delete न करें।

## Image की जरूरत?

- सिर्फ script breakdown/CSV के लिए reference image अनिवार्य नहीं: detailed style notes काम आते हैं।
- Visual style को समझने के लिए दोनों videos के **5 छोटे still reference frames** `visual-references/` में हैं; 15 selected motion strips और tracker sheet `reference-study/analysis/motion-strips/` में हैं। Visual-reading वाले assistant/tool से इन्हें देखना matching में मदद कर सकता है। ये छोटे sampled source images हैं, full-quality original assets नहीं; इनमें source captions भी हो सकते हैं।
- Actual नया video बनाने के लिए नए usable images/layers या 3D models/rigs, animation, voice/audio, renderer और review अलग से चाहिए। एक static image खुद character action नहीं बनाती।

## कहाँ क्या है

| File/folder | उपयोग |
|---|---|
| `SKILL.md` | AI/agent के लिए **एक मुख्य नियम-पत्र**; यह पहले पढ़ें |
| `AGENTS.md` | इसी folder के लिए छोटा routing note |
| `COPY-PASTE-PROMPT.txt` | नया chat शुरू करने के लिए तैयार message |
| `guides/01-IMAGE-STYLE.md` | visual grammar, consistency और image-prompt procedure |
| `guides/02-MOTION-CAMERA.md` | camera, character, object, contact, effects और text animation |
| `guides/03-SCRIPT-TO-CSV.md` | script → beats → scene/second CSV → optional frame controls |
| `guides/04-VOICE-AND-QA.md` | voice availability, facts, privacy और actual delivery checks |
| `templates/` | project brief और खाली reusable CSV headers |
| `examples/` | fictional चाबी demo; planned scenes, image assets और numeric controls—not a video |
| `scripts/` | authored numeric motion tracks को per-frame expand करने वाला optional Python tool |
| `visual-references/` | दोनों videos के low-resolution sampled stills और their index |
| `reference-study/` | दोनों का comparison, motion forensics, original playbook, second maps, sampled strips, method और evidence |

## सीमाएँ और privacy

Pack में full source videos, नया rendered video, original creator के actual prompts/models/rigs, production 3D assets या selected TTS voice ID/audio शामिल नहीं हैं। Exact source settings का दावा नहीं; source observations और creative recommendations अलग हैं। Source images/Drive links private संदर्भ हैं—share या publish करने से पहले rights/permissions check करें। AI की उपलब्ध file-reading, vision, image, voice, renderer और CSV सुविधाओं के अनुसार actual execution अलग होगा; हर platform पर automatic activation या identical result की गारंटी नहीं।
