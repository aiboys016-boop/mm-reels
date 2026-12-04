# Reusable playbook: dynamic Hindi explainer / realistic motion

**लक्ष्य:** दोनों रेफ़रेंस की सामान्य storytelling और visual-motion principles से प्रेरित, लेकिन अपना **मौलिक** script, designs, wording और दृश्य बनाना। नीचे दिए गए timings, numerical values और उपकरण **production starting points हैं, creator की सिद्ध settings नहीं**। ज़रूरत, platform और कहानी के मुताबिक बदलें।

## Phase A — Brief, fact lock और script

1. **एक वाक्य में दर्शक-परिणाम:** “वीडियो के बाद दर्शक ___ समझेगा/करेगा।” विषय, target language, platform, duration, aspect, fps, audience और safety constraints लिखें।
2. **Claim ledger:** प्रत्येक चिकित्सा/इतिहास/विज्ञान तथ्य के लिए प्राथमिक या विश्वसनीय स्रोत, समय-सीमा, sample, uncertainty और approval status दर्ज करें। भावनात्मक कहानी को सिद्ध वास्तविक घटना मत बताइए जब तक प्रमाण न हो। मेडिकल मामलों में expert review लें।
3. **Narrative map:** नीचे का ढाँचा चुनें; समय narration के बाद retime करें, percent को नियम न मानें।
   - **Hook 0–10%:** पहले फ्रेम में व्यक्ति + संदर्भ + ठोस समस्या; एक प्रश्न।
   - **Ground 10–25%:** case/scale/विश्वसनीय source या relevant stakes।
   - **Misconception 25–40%:** जो सहज लगता है उसे साफ़ परखें; strawman न बनाएँ।
   - **Mechanism 40–70%:** बाहरी वस्तु → अदृश्य/अंदर का कारण → शरीर/परिणाम।
   - **Action 70–90%:** सत्यापित, स्पष्ट और सुरक्षित takeaway।
   - **Callback/CTA 90–100%:** शुरुआत की वस्तु पर लौटें; relevant next action दें।
4. **एक beat = एक idea + एक visible action।** वाक्य में आने वाली क्रिया को अपने shot में पहले/उसी आसपास anchor करें—“गिरता है” के साथ सच में object गिरता दिखे; केवल शब्द न उछालें। एक thought 1–4 s या आवश्यकता के अनुसार; हर सेकंड पर जबरन कट न लगाएँ।
5. Narration को प्राकृतिक बोलचाल में लिखें; साँस और pauses के लिए जगह दें। Exact narration, संगीत, आवाज़ और SFX का ज़िक्र नीचे की तरह **proposed** है; यहाँ creator की वास्तविक audio texture/tempo विश्लेषित नहीं।

## Phase B — Visual design और asset planning

### 1. तीन दृश्य modes

- **A: स्थान/मानव:** एक सामाजिक/सांस्कृतिक रूप से सुसंगत स्थान, पहचान-स्थिर पात्र, foreground/midground/background, plausible light और contact।
- **B: exhibit:** एक original, सादे रंग का background; साफ़ मुख्य वस्तु; ज़रूरत पर नाप, तुलना, कार्ड या counter। एक reference जैसा board हूबहू न कॉपी करें।
- **C: mechanism:** वास्तविक वस्तु से जुड़े हुए graphic/3D macro; रंग/आकार को visual metaphor कहें और विज्ञान की सीमा स्पष्ट करें।

Mode के बीच **उसी वस्तु का आकार, सिल्हूट, रंग, orientation और दिशा** मिलाने से continuity बनती है। एक शॉट का अंतिम केंद्र अगले का शुरुआती लक्ष्य बन सकता है; जैसा source में कई बार कण/वस्तु narrative anchor हैं।

### 2. Asset manifest — बनाना शुरू करने से पहले

हर asset के लिए `id, description, dimensions/scale, frame range, source/licence, status, rig/depth, reuse, approval` लिखें। हर scene में unique assets की गिनती बताइए; एक asset को कई दृश्यों में पुनः उपयोग करना वैध है। कम से कम: protagonist, location, hero object, alternate object state, explanatory models/particles, original labels, lighting/sound। **Image ≠ 3D model ≠ rigged character ≠ animated performance**; ज़रूरी चीज़ absent हो तो उसे missing कहें, बनी हुई न मानें।

यदि वास्तविक 3D camera/parallax माँगी गई हो, वस्तु और मुख्य सेट को 3D geometry/usable depth में बनाएँ; character और interactive props में अलग rig, pivots और contact दें। एक flat photo को हिलाकर 3D/character acting का दावा न करें। सीमित 2.5D inserts प्रयोग करने हों तो उनकी सीमा बताकर उपयोगकर्ता की आवश्यकता के विरुद्ध न जाएँ।

### 3. Type और mobile composition

- Source में bold condensed uppercase English headlines दृश्य संकेत हैं। अपनी licensed/available font चुनें; कम शब्द, स्पष्ट contrast, अलग second-line accent। बड़े ज़रूरी हिस्से पर text न चढ़ाएँ।
- Visual draft के लिए उदाहरण guide: शीर्षक शीर्ष के लगभग 10–28% क्षेत्र में, edge से आरामदायक margin; केंद्र/निचले क्षेत्र में मुख्य क्रिया। Mobile UI के top/bottom/right सुरक्षित क्षेत्र को target platform पर जाँचें—ये सार्वभौमिक pixel values नहीं।
- एक अर्थ पर white neutral + एक accent रखें; रंग का अर्थ पूरे नए प्रोजेक्ट में सुसंगत रखें। Screen-reader/caption access और text contrast जाँचें।
- फिल्म grain, vignette या paper overlay को हल्का रखें; असली motion और साफ़ पढ़ने को texture से न दबाएँ।

## Phase C — प्रति-शॉट directing schema

हर shot के लिए [shot template](skill/SHOT-BRIEF-TEMPLATE.md) भरें:

```text
ID / start–end (seconds और 0-based frames) / narrative purpose
World: location, depth, light, material, scale, axis, foreground/mid/background
Subject identity: model/rig + opening pose + closing pose + continuity to next shot
Object action: who moves; XYZ path or screen-normalized path; start/contact/finish
Camera: framing/lens-as-creative-choice, position/look target, path, speed, settle
Timing: anticipation → travel → contact/impact → reaction → follow-through → rest
Secondary: hair/cloth/smoke/particles/light/shadow linked to main action
Text/audio: exact verified VO or provisional cue, label entry/hold/exit, SFX/music plan
Transition: outgoing direction, match target and incoming state; exact frame window
Asset IDs + provenance + open risks + QA evidence
```

अलग `camera_root`, `subject_root`, `prop_root`, `effects_root` और screen-space `type_root` रखें। किसी भी shot में कम-से-कम तीन सवाल पूछें: **कौन-सा object अपनी जगह बदल रहा? क्या चीज़ उसके साथ संपर्क में है? क्या कैमरे को भी बदलना है?** यदि जवाब केवल “पूरी तस्वीर हिलेगी” है, तो action दोबारा डिज़ाइन करें।

## Phase D — Smoothing/easing: एक लागू करने योग्य प्रारम्भिक recipe

### समय और फ़्रेम

- फाइल में `fps` fix करें; उदाहरण: 30 fps पर सेकंड `t` के पास frame `round(t×30)`; 60 fps पर `round(t×60)`। अलग-अलग timestamps source में PTS से भी जाँचें। Rendered 6.000 s at 30 fps = frames 0–179; frame 180 अगला फ़्रेम है।
- 30 fps पर 0.25/0.50/1.00 s लगभग 8/15/30 frames; 60 fps पर 15/30/60। Rounding की वजह से animation event को एक बार absolute time में परिभाषित करें और frame sampling करें, कई स्वतंत्र rounded shots न जोड़ें।
- 60 fps smooth delivery हो सकती है, पर source movement/quality की गारंटी नहीं; native asset performance, render budget और platform तय करें।

### अलग क्रिया, अलग interpolation

- **कैमरा slow push/settle:** `u=clamp((t−t0)/(t1−t0),0,1)`; `S(u)=3u²−2u³`; `position=P0+(P1−P0)S(u)`। Start/end पर speed शून्य; target पर look-at और ज़रूरत अनुसार damping। उदाहरण के लिए केवल 3–6% का purposeful push एक starting point है, template rule नहीं।
- **कार्ड/label प्रवेश:** `Eout(u)=1−(1−u)^3` एक तेज़ शुरुआत और धीरे बैठने वाला उदाहरण; 0.3–0.6 s का शुरुआती परीक्षण, फिर पढ़ने का hold। Overshoot केवल जब दृश्य का वजन अनुमति दे।
- **भारी गिरती वस्तु:** हरकत को generic ease-in-out मत दें। Consistent scale में gravity `z=z0+v0τ−0.5gτ²`, collider पर सही contact, restitution, क्षय और अंत में आराम। यदि stylized visual gravity चाहिए तो स्पष्ट रूप से model करें; penetration और उछाल की ऊँचाई जाँचें।
- **साँप/हाथ:** path के साथ root translation + joints में delayed follow-through; हाथ के लिए shoulder/elbow/wrist/fingers hierarchy और interaction के पहले direction/pose clear। सभी joints में एक ही keyframe/copy-paste curves से कठपुतलीपन दिखेगा।
- **धुआँ/कण:** individual paths + deterministic seed + थोड़ी अलग गति; foreground/background parallax व असमान depth; biology का प्रतीक स्पष्ट करें। Particle speed का होना environmental shake नहीं है।
- **Motion blur:** कैमरा/वस्तु वेग से जुड़ा और नियंत्रित; readable text पर अत्यधिक blur न दें। 180° shutter एक test starting point हो सकता है, measured reference value नहीं।
- Frame-rate-independent damped preview में `alpha=1−exp(−dt/τ)` उपयोगी है। Final render के लिए absolute time या deterministic fixed-step state रखें; wall-clock पर आधारित state से हर export अलग न हो।

पूर्ण संख्यात्मक उदाहरण: [washer-motion-frameplan.csv](examples/washer-motion-frameplan.csv) तथा [व्याख्या और script](examples/WASHER-MOTION-EXAMPLE.md)। यह reference से मापा shot नहीं, अलग generic test है।

## Phase E — Camera grammar: deliberate, not shaking

1. **Establish:** depth वाला वास्तविक set, anchor subject और देखने का लक्ष्य। पहले camera को शांत रखकर actor/action पढ़ाएँ।
2. **Push:** कारण/खोज पर subject की तरफ सीमित, धीमा, smoothed approach; foreground वस्तु और background अलग parallax दें। Camera pivot अलग world-space node हो।
3. **Track / follow:** object पर target maintain करें लेकिन उसके स्वतंत्र motion को कैमरे के बराबर न कर दें; आवश्यक off-screen space छोड़ें।
4. **Transition:** विषय/रंग/आकार match, या छोटा directional whip; blur केवल संक्रमण में, पूरे शॉट में नहीं। Cut पर गलत दिशा का jumping, duplicated object और अचानक color/lighting discontinuity देखें।
5. **Settle:** motion ends before important reading window. अगर कोई camera move कहानी की सेवा नहीं करता, hold करें। हर शॉट में यादृच्छिक zoom या हैंडहेल्ड कंपन इस style का विकल्प नहीं।

## Phase F — Timing, edit और sound

- रिकॉर्ड/दिए गए narration को वास्तविक waveform पर लॉक करें; उसके बाद caption और action sync करें। किसी ASR को verified transcript न मानें। भाषाई/विज्ञान terms की मानवीय जाँच और pronunciation review करें।
- Shot के लिए cue sheet: `frame/second | narration phrase | visible prop action | text entry | planned effect | audio cue source | priority`। अगर संगीत की जानकारी नहीं है, tempo या drop का दावा न करें; creative plan के रूप में प्रस्ताव दें।
- Sound plan उदाहरण मात्र: narration intelligible foreground, ज़रूरत पर subtle contact/cloth/air ambience, transitions पर restrained cues। Rights, licensing, peaks, integrated loudness, noise, clipping और music masking को final output पर जाँचें। **सुनना आवश्यक है; numeric metrics सुनने की जगह नहीं।**
- जिस आँकड़े/ख़बर को headline बनाना हो, denominator और date पढ़ने योग्य रखें; referenced paper की तस्वीर स्वयं से तथ्य साबित नहीं करती।

## Phase G — QA / delivery gate

### Shot-level
- शुरुआत, मध्य, अंत + action के consecutive frames + screen-safe crop। Object वास्तव में हिला? contact/ground shadow/lip, hand anatomy, limb/wall intersections और identity सही? कैमरा/background लगातार और स्थिर?
- Text सही spelling, अर्थ, contrast, safe area, पर्याप्त hold; स्क्रीन पर दिखने वाला दावा verified? Subtitle और narration की alignment?
- Transition का आखिरी/पहला फ्रेम देखें: duplicate/disappearing hand/object, mismatch, unintended flash, blur या exposure jump नहीं होना चाहिए।
- Invisible mechanism को literal color/medical fact की तरह न दिखाएँ; illustration label करें जहाँ आवश्यक।

### Export-level
- सही duration, dimensions, codec, pixel format, sample rate, frame count और full decode verify। Variable-frame-rate, timestamp offset और audio tail का हिसाब रखें।
- Frame metrics/optical flow केवल red flags दें; camera solve या सचमुच smooth performance का दावा नहीं। Human real-time watch (छोटे phone पर भी) और listen separately। Final नहीं देखा/सुना तो उसे साफ़ कहें।
- फ़ैक्ट-check, safety review, provenance/licence, revisions और user approval का छोटा ledger रखें। Editable assets, timeline, font/licence notes, source और QA evidence versioned folder में; पहले का काम overwrite न करें।

## Copy-ready creative prompt

> Create an **original** vertical educational explainer about [TOPIC], [DURATION] at [FPS], for [AUDIENCE]. Begin with [HUMAN EVENT] and a clear question. Ground the claim with [VERIFIED SOURCE AND TIMEFRAME]. Explain the causal chain [A → B → C] using a recurring hero object, readable transitions between a real-looking place and a distinct original exhibit/macro design, and Hindi narration [FINAL SCRIPT]. Do not duplicate reference frames or wording. For each shot supply exact time/frame ranges, stable identities, world depth, camera path and target, subject and independent object motion, anticipation/contact/reaction/follow-through, on-screen text, sound cue plan, transition state, asset IDs and verification. Use physically plausible contact and shadows; no whole-image shake as a substitute for action or 3D camera. Treat medical/statistical claims as reviewed evidence, mark uncertain material, and verify final playback and audio.

इस prompt से तैयार परिणाम अपने आप बने या सत्यापित नहीं होते; actual assets, tools और QA अलग काम हैं।
