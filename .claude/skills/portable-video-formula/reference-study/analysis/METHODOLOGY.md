# Methodology और evidence limits

## Inputs और अखंडता

| Label | User-supplied Drive reference | Verified MD5 | Video |
|---|---|---|---|
| Snake | [Saap Katne Par Ye Sab Kyon?](https://drive.google.com/file/d/1UTTk0BylvrHg1k6zcA3dgrgPf8V9_aeA/view) | `c051466caa95a4432dea5b6e40fdcab0` | 720×1280 H.264; 30 fps; video stream 127.4333 s; audio/container लगभग 127.5341 s |
| Carbon | [Death without pain / angithi](https://drive.google.com/file/d/1AQ869RsRk9GEjjqZT4KexN_GziVLuz0X/view) | `50eaadaba8519f286d2215fd17f8e127` | 1080×1920 H.264; 60 fps; video stream/container 131.3 s |

Drive references private हैं; analysis folder में full videos शामिल नहीं हैं। Link access खाते की permissions पर निर्भर है। Original creator, exact software और model independently verified नहीं।

## वास्तव में क्या जाँचा गया

1. Connected Drive से फाइलें लेकर स्थानीय copies की MD5 मूल metadata से मिलाई गई। `ffprobe` ने resolution, nominal/average fps, codec, video start और stream duration बताया। Snake video start PTS 0.033333 s, audio start 0; CO दोनों 0।
2. OpenCV से **all successfully decoded frames** scan किए: snake 3,823, CO 7,878। हर frame 160×284 grayscale में डाउनसैंपल कर पिछले frame का pixel MAD, changed fraction, grayscale-histogram distance और selected feature optical flow/partial-affine screen proxies निकाले। First frame पर previous-frame metrics खाली।
3. प्रत्येक पूरे video-relative सेकंड के लगभग midpoint पर sampled image निकाली। अंतिम आंशिक सेकंड पर उसका मध्य लिया। Snake के 128 और CO के 132 sampled visuals/contact-sheet cells देखे; उसके आधार पर हर सेकंड की दृश्य/English text annotation हाथ से तैयार की। 1-Hz sample एक सेकंड के भीतर होने वाली सभी घटनाओं को नहीं दिखाता।
4. 15 चुने हुए action/transition sequences में snake के हर 8वें (3.75 samples/s) और CO के हर 15वें (4 samples/s) frame की strips देखीं। [Motion forensics](../02-MOTION-FORENSICS.md) और `motion-strips/` में साक्ष्य हैं। यह चयनात्मक dense inspection है, पूर्ण real-time watch नहीं।
5. CO 49–51.5 s में लाल sphere का 720×1280-scaled frame पर HSV red mask और bounding rectangle center निकाला। 151 frames पर detector ने एक candidate निकाला; हर 0.25 s पर 11 overlay samples देखे। Raw track व chart शामिल हैं; camera और object motion अलग नहीं हैं।
6. Hindi Vosk ASR से decoded mono WAV के शब्द/समय निकाले; second CSV में word midpoint से bins बनाए। Snake audio के पहले AAC frame का PTS 0 है, अगले का लगभग 0.056553 s; बीच में लगभग 0.033333 s का PTS gap है। Extracted WAV में decoded samples लगातार हैं, इसलिए ASR WAV time से container PTS का अनुमान करते समय पहले 1024/44100 s के बाद 0.033333 s जोड़ते हैं; फिर video-relative basis के लिए video start PTS 0.033333 s घटाते हैं। CO में ऐसा शुरुआती gap नहीं मिला। Word CSV में WAV, estimated container और estimated video-relative तीनों समय हैं। Resampling, extraction और ASR से timing error फिर भी संभव है। **ऑडियो को सुनकर या शब्दों को मानव द्वारा verify नहीं किया गया।** Confidence scores calibrated proof नहीं। English OCR का output noisy था; उसे final captions नहीं माना।
7. चुने हुए health/statistical claims का अलग WHO/CDC/primary-paper check [fact-safety file](../04-FACT-SAFETY-AND-RIGHTS.md) में है; यह समस्त स्क्रिप्ट का fact-check नहीं।

## दो मुख्य सीमाएँ

- सब फ़्रेमों पर numeric scan ≠ सब फ़्रेमों का semantic/manual analysis। किसी भी cut, easing या object motion को source के वास्तविक playback और finer frame review से पुष्ट करना होगा। उच्च MAD/histogram thresholds को दृश्य कट की सूची न मानें।
- ‘Camera-like screen motion’ ≠ authentic 3D camera movement। Optical flow में background, independent object, camera, graphics, compression, optical blur और editing एक साथ हैं। अंतिम MP4 से creator का software, original rig, exact keyframes, speed curves, assets के provenance या workflow प्रमाणित नहीं होते।

## Reproduce — local source और dependencies होने पर

Python 3, OpenCV (`cv2`), NumPy और Pillow आवश्यक हैं। स्कैन output खुद का एक अलग folder बनाएगा; यह source को modify नहीं करता। वीडियो की permissions/license जाँचें। उदाहरण में paths बदलें:

```bash
python analysis/reproduce_frame_scan.py /path/to/source.mp4 sample /path/to/output
python analysis/reproduce_motion_strip.py /path/to/source.mp4 /path/to/action.jpg \
  --start 34.5 --end 36.5 --step-frames 15 --columns 6
```

पहला script एक per-decoded-frame CSV, metadata JSON और प्रत्येक whole-second midpoint की downsized JPEGs बनाता है; fractional final second को अलग निकालना होगा। Frame index/fps समय को source PTS का पूर्ण विकल्प न समझें। दूसरा script sample strips बनाता है; `step-frames` को source fps के अनुरूप चुनें। Rebuilding का निष्पादन साफ़ वातावरण में अलग से verify नहीं किया गया है; यहाँ original environment में scanner और strip generation चलाए गए।
