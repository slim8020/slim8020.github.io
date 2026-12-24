# Wolha | Sources and measurement guide

[Open Wolha in English](https://slim8020.github.io/en/) · [Korean notes](../references.md) · [Measurements](../reading.js) · [English readings](stories.js)

Wolha is a playful introduction to *gwansang*, a tradition of reading the face. We draw on historical texts for symbolism and use a photograph to select an original story. The stories, numeric cutoffs and suggestions are our own. Facial measurements do not establish what a person is like or what will happen to them.

## What the six readings draw on

| Theme | Traditional source | How Wolha adapts it |
|---|---|---|
| Overall fortune | The Five Mountains refer to the forehead, chin, cheekbones and nose. | We compare the length of the outline with its width and look at how it narrows toward the jaw. |
| Connections | The Palace of Siblings is associated with the brows, including long and crescent shapes. | Brow span and curvature inspire stories about family and friendship. |
| Home and surroundings | The edition cited below places the Palace of Property at the eyes. | Eye spacing and the angle of the outer corners inspire suggestions for everyday spaces. |
| Prosperity | The nose and its surroundings feature in the passage on wealth. | Width and length suggest different metaphors for resources. No personal finances are inferred. |
| Work and opportunity | The Palace of Career lies at the center of the forehead and the Palace of Life between the brows. | We use two widths as proxies. A frontal photograph does not measure the actual hairline or forehead depth. |
| Communication | The mouth is described as an office of intake and output. | Lip thickness and mouth width suggest stories about exchanging words. |

See the *Encyclopedia of Korean Culture* entries on [gwansang](https://encykorea.aks.ac.kr/Article/E0004873) and [the face](https://encykorea.aks.ac.kr/Article/E0036194), the [Arts section of Gujin Tushu Jicheng, volume 631](https://zh.wikisource.org/zh/欽定古今圖書集成/博物彙編/藝術典/第631卷) under 十二宮訣, and the [opening volume of Shenxiang Quanbian](https://www.arteducation.com.tw/guwen/bookv_46653FD803893E4FA7086FB6634935C8.html) under 出納官. These online texts are in Korean and Chinese.

## How your photo becomes a reading

[MediaPipe Face Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/web_js) supplies the facial landmarks. Your browser measures the original and a mirrored copy using pixel distances. We average the two readings and round the results to one decimal place. This comparison cannot rule out problems that affect both views, such as a close camera or hidden features.

Each measure has three ranges, separated by two cutoffs. Values at a cutoff go in the higher range. Each pair of measurements selects one of nine stories for its theme. If either measurement differs by more than the allowed gap between views, the theme is skipped. All values below are percentages and gaps are percentage points, except for the eye angle in degrees.

| Measurement | Cutoffs | Allowed gap |
|---|---:|---:|
| Face height / face width | 120, 130 | 4 |
| Jaw width / face width | 74, 80 | 3.5 |
| Brow span / eye width | 142, 162 | 12 |
| Brow rise / brow span | 7.5, 12.5 | 4 |
| Inner eye gap / average eye width | 104, 122 | 10 |
| Mean outer eye corner angle | 2°, 6° | 3° |
| Nose width / inner eye gap | 94, 108 | 9 |
| Nose length / face height | 29, 32 | 2.2 |
| Upper forehead width / face width | 80, 85 | 3.5 |
| Brow gap / inner eye gap | 66, 80 | 11 |
| Mouth width / nose width | 136, 156 | 12 |
| Combined lip thickness / mouth width | 24, 31 | 6 |

The featured story comes from the pair of measurements that stand out most relative to the middle of each range. The [selection code](../reading.js) caps each contribution equally. This ranking is an editorial choice, not a confidence score.

## Getting a clear reading

Use a well-lit, front-facing photo at about arm’s length. Keep your eyes open and relax your brows and mouth. Wolha skips affected features when it detects a blink, smile or other movement. It asks for another photo if the face is cut off, too small, angled too far, or if fewer than three themes remain.

The measurements and photo are processed in your browser. Sharing includes the title, short story and link only. The site remembers a manual language choice on your device when storage is available.

## Further reading and limitations

- [Derakhshan et al., 2024](https://pubmed.ncbi.nlm.nih.gov/37543968/) studied how short camera distances distort facial proportions.
- [Farkas et al., 1985](https://pubmed.ncbi.nlm.nih.gov/3883374/) tested classical proportions in a specific sample. Wolha’s ranges are not population norms.
- [Todorov et al., 2015](https://pubmed.ncbi.nlm.nih.gov/25196277/) and [Foo et al., 2022](https://pubmed.ncbi.nlm.nih.gov/34609231/) discuss the limits of inferring traits from faces. Neither study validates fortune-telling.

The [tests](../reading.test.mjs) use synthetic points to check the 54 story selections, transformations and rejection rules. They do not measure the accuracy of predictions or prove that real-world photos will always produce the same results.
