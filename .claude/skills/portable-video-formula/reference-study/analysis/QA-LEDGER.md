# Delivery QA ledger

| जाँच | परिणाम | सीमा |
|---|---|---|
| दोनों downloaded source की MD5 बनाम Drive metadata | match | Source copies ZIP में नहीं; Drive access/permissions उपयोगकर्ता के खाते पर निर्भर |
| Frame CSV | Snake 3,823 rows, 0–3822; CO 7,878 rows, 0–7877; कोई frame-index gap नहीं | केवल सफलतापूर्वक decoded frames; Snake OpenCV reported 3,826 का अंतर अनसुलझा |
| हर सेकंड की CSV | Snake 128 contiguous intervals और CO 132; सभी frame ranges पूरी तरह cover, अंत में क्रमशः 13 और 18 frames | Visual/text एक sampled moment पर; न हर frame का human label |
| Dense motion inspection | 15 source strips मौजूद; 7 snake, 8 CO; अलग 11-sample tracker QA sheet | 3.75/4 samples प्रति सेकंड, चयनित भाग; real-time review नहीं |
| Molecule track | 151 consecutive source frames पर detection; 11 sampled overlays visual spot-check | Color mask पर गलत/bias संभव; पूर्ण manual tracking नहीं, camera अलग नहीं |
| Reference audio | EBU integrated loudness/LRA/true-peak और thresholded silence माप; ASR शब्द समय दर्ज | मानव-श्रवण/voice, music और effects का subjective review नहीं; ASR अप्रमाणित |
| Scripts | Scanner ने अलग 2-second test में 60 snake frames decode किए; motion-strip tool से 13 samples निकले; washer plan CSV पुनः बिल्कुल वैसा generate हुआ | नए environment में dependency installation/portability और पूरे स्रोत का पुनर्निर्माण अलग से test नहीं किया |
| Link integrity | Delivery Markdown relative file links मौजूद; timeline/frame/example counts और coverage checks पास | UI में सभी individual links/फाइलों के user-side navigation का end-to-end परीक्षण नहीं |
| Fact check | चुनिंदा high-risk claims के लिए WHO/CDC/study/news sources देखें | पूरी narration और हर case का comprehensive medical fact-check नहीं |
| Source/creator workflow | संदेह और प्रस्ताव अलग लिखे | Exact tools/model/rig/original easing की स्वतंत्र पुष्टि नहीं |

कुल 11,701 decoded video frames और 260 second intervals हैं। कोई अंतिम creative video इस task में render नहीं किया गया; यह analysis और production skill package है।
