# Per-frame CSV: fields और उपयोग

दो फ़ाइलें हर **सफलतापूर्वक decoded फ़्रेम** के लिए एक row देती हैं:

- `snake-30fps-all-decoded-frames.csv` — 3,823 rows, frame 0–3822, वीडियो अवधि 127.4333 s।
- `carbon-60fps-all-decoded-frames.csv` — 7,878 rows, frame 0–7877, वीडियो अवधि 131.3000 s।
- `carbon-CO-red-sphere-screen-track-49-51_5s.csv` — CO के 49–51.5 s के 151 लगातार फ़्रेमों में लाल sphere के color-mask bounding box का अनुमानित center। 11 sampled tracking overlays देखे गए, सभी frames की manual validation नहीं। यह camera/object मिश्रित **screen-space** track है।

## समय

`frame` zero-based है और `time_s = frame / nominal_fps`, पहले decoded video frame के सापेक्ष। यह frame-by-frame container PTS की extraction नहीं है। Carbon video start PTS लगभग 0; snake video start PTS लगभग 0.033333 s जबकि audio लगभग 0। इसलिए source player के container-time और snake video-relative समय में लगभग एक फ़्रेम का अंतर संभव। Snake में OpenCV ने 3,826 frames report किए थे, पर केवल 3,823 decode हुए; कारण अज्ञात। वीडियो stream की अवधि को container/audio tail से न मिलाएँ।

## Main frame-CSV columns

| Column | अर्थ / units |
|---|---|
| `frame`, `time_s` | zero-based decoded index और लगभग video-relative seconds |
| `mean_luma` | 160×284 grayscale की औसत चमक, लगभग 0–255 |
| `diff_mad` | पिछले decoded frame से average absolute grayscale difference, 0–255; पहला frame खाली |
| `frac_diff_gt5` | pixels का अंश जिनका absolute grayscale change > 5; 0–1 |
| `hist_delta` | normalized 32-bin grayscale histograms के बीच half-L1 distance, 0–1 |
| `exact_repeat_downscaled` | पिछले 160×284 gray frame से bit-identical होने पर 1; पहला frame खाली। Compression/grain के कारण 0 होने से meaningful action सिद्ध नहीं। |
| `tracked` | `goodFeaturesToTrack` से शुरू किए points में optical-flow से मिले points की संख्या |
| `inlier_fraction` | tracked points में affine RANSAC inliers का अंश; अधिक होने का अर्थ true 3D camera solve नहीं |
| `center_dx_pct_w`, `center_dy_pct_h` | fitted partial-affine transform से frame center का प्रति-frame screen shift, क्रमशः width/height के प्रतिशत में |
| `scale_pct` | fitted partial-affine uniform scale की पिछले frame से प्रतिशत तब्दीली; intrinsic object और perspective अलग नहीं |
| `rotation_deg` | fitted 2D affine rotation, degrees per adjacent frame |
| `median_flow_px` | tracked feature displacement का median, **160×284 analysis pixels per frame**, native pixels नहीं |
| `fit_resid_px` | inlier affine residual का median, 160×284 pixels |

Feature खोज region x = 4–96%, y = 26–88% है। Object, text, आंशिक occlusion, morph, तेज़ blur, cut, compression और parallax RANSAC/flow को धोखा दे सकते हैं। खाली cells पर्याप्त track/fit न मिलने पर हैं। इनके आधार पर actual camera XYZ, optical focal length, अलग-अलग object rigs, original easing curves या smoothness की ground truth घोषित न करें। 30 बनाम 60 fps के adjacent-frame differences को सीधे speed या quality ranking के तौर पर तुलना न करें।

## Second CSV में automated flags

`max_adjacent_frame_MAD_0to255` उस अंतराल में सबसे बड़ा `diff_mad`, और `max_change_frame_0based` उसका frame है। `high_change_candidate_frames_MAD20_hist025` दोनों thresholds (`diff_mad ≥ 20`, `hist_delta ≥ 0.25`) पार करने वाले frames की संख्या है—**कट की संख्या नहीं**। Text animation, flashes, dissolve, object crossing और camera move भी इसे trigger कर सकते हैं; बहुत-से वास्तविक edits छूट सकते हैं। Frame 0 के पिछले frame की तुलना नहीं होती; दूसरे सेकंड के पहले frame की तुलना पिछले सेकंड के आख़िरी frame से होती है।

हर सेकंड का दृश्य/स्क्रीन टेक्स्ट एक दृश्य sample पर पढ़ा गया है, सेकंड के प्रत्येक frame का description नहीं। ASR शब्द अनुमानित/अप्रमाणित हैं। उपयोग और पुनरुत्पादन के लिए [methodology](../analysis/METHODOLOGY.md) देखें।
