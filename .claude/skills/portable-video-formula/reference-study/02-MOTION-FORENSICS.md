# Motion forensics: क्या वस्तु चलती है, क्या स्क्रीन बदलती है?

## पढ़ने का तरीका

- नीचे दिए समय **पहले decoded video frame से** हैं। स्नेक स्ट्रीम का container start लगभग +0.0333 s है।
- हर लिंक एक वास्तविक source से निकाली गई **sampled contact strip** है। Snake में हर 8वाँ फ़्रेम = 3.75 samples/s; CO में हर 15वाँ = 4 samples/s। Stripe के अंदर वास्तविक sample समय और frame index अंकित है। यह घना नमूना है, real-time playback या हर फ़्रेम की मानवीय समीक्षा नहीं।
- **O** = उन सैंपलों में दिखा; **I** = स्क्रीन गति की सम्भावित व्याख्या; **R** = नया वीडियो बनाने का सुझाव। किसी I/R को creator की असली तकनीक न समझें।

## 1. साँप: सात क्रिया-विश्लेषण

| संदर्भ और समय | O: object/actor की हरकत | O/I: framing और edit | R: काम करने योग्य निर्माण-विचार |
|---|---|---|---|
| [Opening 0–2.4 s](analysis/motion-strips/snake-opening.jpg) | पैर के पास साँप का सिर नीचे-दाएँ से आता; लगभग 0.8 s के सैंपल में पैर के बहुत पास। बाद में सिर फ़्रेम से हटता है। | लगभग 1.3 s पर पैर का अलग बड़े आकार का फ़्रेम; पानी/चाँद कथा-स्थान कायम रखते हैं। सटीक कट-पॉइंट सैंपल से तय नहीं। | शरीर के head और spine के लिए अलग नियंत्रक; leg एक stable contact object; spline deformation, फिर contact/hold; ripple अलग secondary layer। |
| [Dry bite 36–40.3 s](analysis/motion-strips/snake-dry-bite.jpg) | 37.3–37.9 पर जबड़े की पोज़ खुलती; 39.2 पर पैर पर दो बिंदु; सिर बाद में दाईं ओर बदलता। | 37.9 और 38.1 s के बीच रचना close हो जाती है। स्केल और object दोनों बदल सकते हैं; actual lens move ज्ञात नहीं। | articulated jaw + curved spine, विश्वसनीय दूरी; केवल काटने पर संपर्क, फिर एक छोटा recoil; घाव और gland कट-अवे अलग सामग्री। |
| [Approach 42.5–46 s](analysis/motion-strips/snake-approach.jpg) | 43 के बाद नीचे-दाएँ से सिर बाएँ बढ़ता; 45.2–45.7 पर पैर ऊपर/झुकी पोज़ में आता। | पैर/खेत सापेक्ष anchor हैं; बाद में दृश्य में horizontal blur और कमरे का रंग। | साँप head को path पर चलाएँ, body को पीछे delayed follow-through दें; पैर पर anticipation, heel-to-toe pivot, जमीन पर पहले contact, फिर lift। |
| [Clock 62–65.5 s](analysis/motion-strips/snake-clock.jpg) | सुइयों की दिशा बदलती है; घड़ी-चेहरे के wedges एक-एक कर बाहर सरकते/घूमते हैं। | गोल घड़ी और नीचे की फोटो अधिकांश समय केंद्रित संदर्भ रहती है। | स्वतंत्र wedge pivots; प्रत्येक को stagger, rotation, अलग exit velocity; टूटी सतह के नीचे दूसरी dark disk। कैमरे की shake से टूटना न बनाएँ। |
| [Krait 83–91 s](analysis/motion-strips/snake-krait.jpg) | दरवाज़े पर पतली आकृति आती है; रोशनी की पट्टी से बिस्तर की ओर बढ़ती; बाद में हाथ के पास से दाएँ/ऊपर हटती। | कमरे में पहले चटाइयाँ ज़्यादा दिखती हैं; 87.8–88.1 s के नमूनों में हाथ का बड़ा close shot। वैश्विक framing और साँप की गति साथ हो सकती हैं। | floor पर locked snake path + articulated bends; camera का pull/close अलग rig; हाथ के आसपास penetration/scale की जाँच; light beam का आकार धीरे बदले। |
| [Horse 105–109.3 s](analysis/motion-strips/snake-horse.jpg) | दस्ताने वाला हाथ/सिरिंज घोड़े की गर्दन तक आता; 107 s के आसपास कार्ड/कैलेंडर बदलते; फिर हाथ हटता है। | एक sampled insert में हाथ बड़ा दिखता, बाद में फिर अलग आकार/स्थान। घोड़े का पूरा शरीर वास्तविक skeletal rig है या नहीं, अज्ञात। | rigged hand/fingers और syringe अलग; needle के approach, pause, withdrawal तथा पशु का आराम से breathing/blink independent; चिकित्सा क्रिया विशेषज्ञ से सत्यापित। |
| [Antibodies 110–114 s](analysis/motion-strips/snake-antibody.jpg) | टनल में लाल कण व पीले रूप और बाद में नीले Y-जैसे चिह्न बढ़ते; लैब की बड़ी बोतल में रंग-विभाजन और छोटी vial से जुड़ी ट्यूब। | लगभग 112.4–112.7 s में टनल से lab frame; मॉडल जैव-प्रक्रिया का सरलीकरण है। | particles को अलग trajectories, depth, scale और कुछ occlusion दें; bores/tube का साफ़ connection व तरल-सीमा progressive रखें; scientific approval अलग। |

## 2. CO: आठ क्रिया-विश्लेषण

| संदर्भ और समय | O: object/actor की हरकत | O/I: framing और edit | R: काम करने योग्य निर्माण-विचार |
|---|---|---|---|
| [Man → brazier 7.5–11 s](analysis/motion-strips/carbon-whip-brazier.jpg) | फ़ोन/व्यक्ति के बाद गोल बर्तन और कोयला लक्ष्य-वस्तु बनते हैं। | लगभग 8.25–8.75 s पर तेज़ lateral blur; 9.25 s तक बर्तन केंद्रित; 10.5 s के आसपास बर्तन का radial enlargement/blur। कम नमूना exact duration नहीं बताता। | स्पष्ट outgoing direction → छोटे blur transition → incoming prop → स्थिर settle; टेक्स्ट को सुरक्षित और पढ़ने योग्य रखें। यह ज़रूरी नहीं कि वास्तविक camera whip ही हो। |
| [Coal 33.5–36.5 s](analysis/motion-strips/carbon-coals.jpg) | 34.5–35.0 s में कई काले टुकड़े ऊपर से पात्र में आते; 35.25–35.5 s में लाल चमक उभरती। | दो बर्तनों से एक पात्र पर फ़ोकस, फिर नाम/दूसरी टेक्स्ट लाइन। | हर टुकड़े का अलग आकार/rotation, gravity, rim collision, occlusion; उसके बाद emissive ramp और flicker। केवल पूरे बर्तन को हिलाना इस क्रिया की जगह नहीं लेता। |
| [CO molecule 47–51 s](analysis/motion-strips/carbon-molecule.jpg) | 48.25–49 s पर काला/लाल गोला दिखाई देता, नज़दीक आता और linked मॉडल बनता; बाद में उसका स्थान व कोण बदलते हैं। | 49.75–50.25 s में आग/बैंगनी background से mustard बोर्ड, फिर मॉडल बोर्ड पर बना रहता है। | दोनों spheres के अलग trajectories और यथासंभव coherent bond; वही prop transition के दोनों ओर identity lock से रखें। |
| [Room gas 53.5–56.5 s](analysis/motion-strips/carbon-room-gas.jpg) | अनेक काले/लाल कण कमरे में अलग-अलग स्थानों पर बदलते हैं; धुएँ का आकार भी बदलता है। | कमरा/परिवार अधिकांश सैंपलों में स्थिर संदर्भ है; शीर्षक दो चरणों में। | world-space particle population, random seed, turbulence, varied depth/occlusion; सुरक्षित सीमा में layer density ताकि पात्र ढक न जाएँ। CO अपने आप रंगीन कण नहीं होता: यह दृश्य प्रतीक है। |
| [Binding 68–72 s](analysis/motion-strips/carbon-oxygen-binding.jpg) | लाल binding site के आसपास सियान जोड़े अनेक दिशाओं में चलते; केंद्रीय मॉडल और एक छोटा रंगीन prop बना रहता है। | लगभग 70.5–70.75 s पर एक बड़े site से चार-भागीय मॉडल वाले व्यापक फ़्रेम में बदलाव। | मुख्य binding landmark स्थिर रखें; छोटे कण अलग paths पर; foreground और distant particles के scale व defocus अलग रखें। वैज्ञानिक विवरण verify करें। |
| [Reach 90.5–94 s](analysis/motion-strips/carbon-reach.jpg) | 90.75–91.25 s में हाथ ऊपर आता; कुछ देर उद्देश्य-स्थिति में है; 93–93.5 s में नीचे गिरता। | दूर दरवाज़ा और room geometry लक्ष्य बनते; अंत में रचना चौड़ी/छोटी दिखती और फिर city shot। | arm/hand rig में shoulder→elbow→wrist lag, fingers फैलना, hold, फिर gravity-सदृश collapse और बिस्तर पर contact; camera का pull अलग keyframe। |
| [Extinguish 110–114.5 s](analysis/motion-strips/carbon-extinguish.jpg) | हाथ बर्तन लाते; 112.25–112.75 s में जलधारा/भाप दिखाई देती और कोयलों की चमक घटती; बाहर के शॉट में हाथ पात्र को छोड़ता है। | family background, foreground हाथ/पात्र और आग तीन विभिन्न attention layers हैं; 113 s तक exterior है। | पात्र tilt, spout और जलधारा का connection, impact पर steam/brightness reaction, फिर अगले shot में वही object identity; hazard guidance अलग clinical review से। |
| [Wake 128.5–131.25 s](analysis/motion-strips/carbon-wake.jpg) | फ़ोन रोशन होता और लगभग 130 s के बाद आँख-पोज़ बदलती है। | 130.75–131.25 s में framing चौड़ी होकर दूसरे व्यक्ति को शामिल करती है; यह CTA का प्रतीकात्मक scene है। | पहले phone light cue, फिर eyes/blink, फिर controlled reveal; facial movement rig से, केवल background plate से नहीं। |

## 3. एक वास्तविक frame-by-frame object track

**केस:** CO वीडियो का लाल sphere, 49.000–51.500 s; सभी 151 source frames पर color-mask + bounding-box center से स्क्रीन-पोज़ निकाली गई। [पूरा CSV](frames/carbon-CO-red-sphere-screen-track-49-51_5s.csv) · [ग्राफ़](analysis/carbon-red-sphere-screen-path.svg) · [11 sampled tracker overlays](analysis/motion-strips/carbon-sphere-tracker-QA.jpg)।

| समय | frame | x (% चौड़ाई) | y (% ऊँचाई; नीचे की ओर बढ़ता) |
|---:|---:|---:|---:|
| 49.00 | 2940 | 60.21 | 36.13 |
| 49.50 | 2970 | 55.14 | 42.77 |
| 50.00 | 3000 | 64.79 | 43.32 |
| 50.50 | 3030 | 64.72 | 40.86 |
| 51.50 | 3090 | 66.53 | 40.98 |

क्या पता चलता है: **वस्तु का screen position बदलता है**, दिशा/मात्रा स्थिर नहीं, और बाद के कुछ सैंपल अपेक्षाकृत एक ही क्षेत्र में हैं। यह पूरे फ़्रेम को ज़ूम करने के एकमात्र अनुमान से अधिक सटीक है। क्या नहीं पता चलता: उस कुल परिवर्तन का कौन-सा हिस्सा 3D object, simulated camera, 2D layer या बदलते edit से आया; 49.75–50.20 s के आसपास background भी बदलता है। Mask चमक, anti-aliasing, compression और shape के कारण थोड़ा biased हो सकता है। 151 में सभी frames पर detector ने परिणाम दिया, लेकिन केवल 11 overlay images visually spot-check किए गए—सभी 151 tracking boxes मानव-जाँचित नहीं।

इस track से creator के असली Bézier points, animation software, real-world velocity या perceptual smoothness तय नहीं होते। पर यह एक अच्छी motion-check की शुरुआत है: **एक चलता object, एक anchored environmental feature, और यदि संभव हो camera path—तीनों अलग-अलग record करें।**

## 4. Motion layers को अलग परिभाषित करें

1. **Screen/global transform:** समूचे दृश्य में push/pull/whip या कट। 2D affine fit केवल screen proxy है।
2. **Hero subject:** साँप/हाथ/अंगीठी की root translation, rotation और scale; एक प्रॉप की identity अगले shot तक।
3. **Articulation:** साँप jaw/spine, इंसानी shoulder/elbow/wrist/fingers या eyelids; अलग pivots और limits।
4. **Physical interaction:** साँप-पैर दूरी, हाथ-हैंडल पकड़, कोयले-पात्र collision, पानी-पात्र का source/target, reaction एवं shadow।
5. **Secondary:** धुआँ, कण, कपड़े, रोशनी, अनुषंगी असंतुलन—मुख्य क्रिया के साथ coherent, पर अलग।
6. **Graphic/type:** label, आलेख, text reveal, masks; इन्हें camera को हिलाकर simulate न करें।

**दो बराबर दिखने वाले सैंपलों के बीच सूक्ष्म गति हो भी सकती है और नहीं भी।** कोई स्वतन्त्र skeletal movement नहीं दिखता तो “नहीं दिखा/अभी अनिश्चित” लिखें; न उसे मनगढ़ंत समझें, न पूरे वीडियो को static कहें।

## 5. Action-quality checklist

- Viewer बिना text के object का **start → action → contact → result** पहचान सकता है?
- Camera का अपना target और trajectory है, या पूरा चित्र बस कांप रहा है?
- चलते हिस्से के नीचे support/foot/hand का contact बना है? वस्तु सतह को penetrate तो नहीं करती?
- Acceleration context-संगत है? हाथ उठने में तैयारी/hold; गिरते कोयले में gravity; particle में continuous flow; captions में entrance के बाद पर्याप्त reading hold।
- Object screen motion और background की motion अलग-अलग देखें; इतना ज़ोर से न बढ़ाएँ कि artificial sliding/zoom दिखे।
- Source analysis में अनुमान को observation से अलग रखें; final production में normal-speed playback, close inspection और actual listening के बिना “स्मूद/स्थिर/सुनने में सही” का प्रमाण न दें।
