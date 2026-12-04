# Audio और script: क्या मापा, क्या नहीं

**महत्वपूर्ण:** इस अध्ययन में किसी reference को मानवीय रूप से सुना नहीं गया। आवाज़ की गुणवत्ता, emotion, gender, music, sound effects, exact pauses और pronunciation के बारे में नीचे कोई अनुमान नहीं है। Hindi Vosk का output एक **अप्रमाणित draft** है; विशेषकर साँप के नाम, दवा और “ज़हर” जैसे शब्दों में गलतियाँ हैं। Final script बनाने से पहले source सुनकर edit करें।

## 1. Quantitative audio माप

Original stereo track पर FFmpeg `ebur128=peak=true` का decode आधारित परिणाम:

| माप | Snake | CO |
|---|---:|---:|
| Integrated loudness, पूरी mix | −24.1 LUFS | −24.7 LUFS |
| Loudness range | 3.1 LU | 2.5 LU |
| True-peak estimate | लगभग −7.3 dBTP | लगभग −7.7 dBTP |
| Decoded 16-kHz mono ASR WAV | 127.5008 s | 131.2856 s |
| Vosk द्वारा पहचाने गए unverified tokens | 399 | 416 |
| Tokens / decoded WAV minute | लगभग 187.8 | लगभग 190.1 |

ये पूरी mix के माप हैं, केवल narration के नहीं। LUFS से आवाज़ का लहजा, संगीत का प्रकार, अच्छी clarity, platform compliance या subjective quality निर्धारित नहीं होती। True peak और LRA decoder/filter माप हैं, reproduction के अनिवार्य target नहीं। ASR token/min वास्तविक verified word rate नहीं: model छूट/दोहराव/गलत token और Hindi tokenization दोनों माप को बदल सकते हैं।

`silencedetect=noise=-40dB:d=0.3` पर snake track में लगभग 3.667–3.995 s और CO track में लगभग 2.787–3.099 s के एक-एक threshold interval मिले। यह पूरी mixed signal के स्तर का पता देता है, **speech pauses की सूची नहीं**; धीमा background, अलग threshold और decoding परिणाम बदल सकते हैं। छोटे विराम इस test में नहीं गिने जाते।

10-second blocks में decoded mono mix का RMS और ASR token counts [इस CSV](analysis/audio-10s-RMS-ASR.csv) में हैं। अंतिम छोटे blocks की प्रति-मिनट extrapolation विशेष रूप से अस्थिर है। RMS dBFS को LUFS के बराबर न समझें।

## 2. Script की खोज के लिए files

- [Snake: प्रत्येक audio word का अप्रमाणित Vosk समय](timelines/snake-asr-word-timing-UNVERIFIED.csv)
- [CO: प्रत्येक audio word का अप्रमाणित Vosk समय](timelines/carbon-asr-word-timing-UNVERIFIED.csv)
- [Snake प्रति-सेकंड दृश्य + ASR](timelines/snake-every-second-readable.md)
- [CO प्रति-सेकंड दृश्य + ASR](timelines/carbon-every-second-readable.md)

Word CSV में decoded WAV time, अनुमानित original container audio PTS और पहले वीडियो फ़्रेम से अनुमानित time अलग हैं। Snake के audio frames में शुरुआती 0.0333 s PTS gap है जो continuous WAV में नहीं रहता; gap तथा video-start PTS को ध्यान में रखकर अनुमानित alignment निकाला गया। Exact word-level lip/voice sync या किसी line की सत्यता का प्रमाण नहीं। [पूरी पद्धति](analysis/METHODOLOGY.md)।

## 3. दो वीडियो के narrative functions

ASR + sampled visuals के स्तर पर दोनों में vocal narrative एक विचार को चित्र के concrete object से जोड़ता दिखाई देता है। Snake में उत्तर की दिशा “बचने का कारण किसे मानना चाहिए?” से शुरू होकर समय, venom के असर और treatment तक जाती है। CO में family-case से अंगीठी, गैस, शरीर, risk और prevention तक कारण-श्रृंखला चलती है। यह **कथानक और मोटा alignment** है, audio में tone/inflection का प्रमाण नहीं।

## 4. नया narration बनाते समय

1. अनसुने ASR को शब्दशः copy न करें; original script और independently verified facts लिखें।
2. Voice की भाषा/उच्चारण, pacing और emotional restraint creator-style की एक creative choice हो सकती है; sample व user preference से चुनें, पुराने source की unverified copy नहीं।
3. Actual recorded take के आधार पर word-level caption alignment करें; estimated token rate से duration तय करके उसे final न कहें।
4. Record/export के बाद dialogue/music/SFX की सुनकर जाँच, clipping, audible dropouts, rough cuts, readability और loudness अलग से verify करें। Platform का ताज़ा loudness guidance ज़रूरत पर जाँचें; reference के −24 LUFS को सार्वभौमिक लक्ष्य न मानें।
