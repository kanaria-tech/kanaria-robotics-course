// C3.G21 of deck C3_2: following one thing. Called by C3_part2_deck_slides_c.js.
// The program on the slide is run by C3/C3_part2_check_code_on_slides.py
module.exports = async (H) => {
  const { D, X, A, src, big, fig, cites, eqc } = H;
  const R = require('./C3_part2_one_thing_numbers.json'),
    t = R.table,
    m = R.tests['sure / detector'];
  let s;

  s = D.deep(
    'C3.G21',
    'Text left',
    'The score as a formula',
    [
      'What step 3 of the tracker calculates, and what the other scores in the window tell.',
      'a: pixels of the template, b: pixels of the piece of the picture, with their averages ā and b̄. The score s lies between −1 and 1.',
      'A brighter lamp or more contrast changes nothing. A turn or another size does.',
      '**PSR** compares the highest score with the rest: μ is their average, σ their standard deviation. One clear peak gives a large number.',
      'In our film: **5.5** with the trolley, **2.3** behind the boxes.',
    ],
    `NORMALISED CORRELATION
It is the cosine of the angle between two long vectors, after the average of each one has been taken away. OpenCV: cv2.matchTemplate with TM_CCOEFF_NORMED.
The plain product without the averages is not useful: a bright wall gives a large number with every template (Lewis, 1995).

COLOUR: calculate with all three tables together.

PSR (peak to sidelobe ratio, from the MOSSE paper of 2010): the 11 x 11 places around the peak are left out, the rest gives mu and sigma. For the MOSSE filter the authors report 20 to 60 while all is well, and about 7 as a sign of occlusion or failure. Our numbers are smaller, because normalised correlation has broad peaks. So a limit from one method cannot be used for another one.

THE PICTURE: film "behind", number 4, the pictures at 2.0 s and 4.75 s, windows with 70 pixels on every side. The first template is used.

LIMITS: the score knows nothing about time. A double has the same score as the thing itself. Networks learn a better comparison, one that ignores a turn and still sees the difference between two similar things.`,
  );
  await fig(s, A + 'C3_part2_G21_peak.png', 'Two search windows with the score of every place. With the visible trolley there is one dark spot and a best score of 0.85. With the hidden trolley all places are pale, the best score is 0.27');
  eqc(s, 'g21ncc', 5.7, 4.5, 4.6, 1.35, 20);
  eqc(s, 'g21psr', 10.45, 4.5, 2.28, 1.35, 18);
  src(s, `${cites('lewis1995', 'bolme2010')}. Film: own simulation`, 5.7, 6.1, 7.03);

  s = D.deep(
    'C3.G21',
    'Title only',
    'A tracker in 22 lines',
    null,
    `CODE
The program needs only NumPy. It makes its own film: a random pattern moves 6 columns per picture through a room and passes behind a post. The light grows by 5 percent per picture.

WHAT IT PRINTS (run in December 2026 with NumPy 2.5):
1 found column 11 score 0.99
2 found column 17 score 0.99
3 found column 23 score 0.99
4 found column 29 score 0.82
5 LOST  column 35 score 0.27
6 LOST  column 41 score 0.27
7 found column 47 score 0.82
8 to 10 found, score 0.99

LINES TO TALK ABOUT
max() of a list of pairs takes the pair with the largest score.
speed is the last movement. This is the smallest possible filter. A Kalman filter would smooth it and would say how large the window should be.
reach grows by two columns for every picture without a sight, and becomes small again at the next one.

TRY: make the post wider, 36:60 in place of 36:48. The program still finds the pattern again. Then set the limit to 0.2. In picture 7 it says "found" at column 45. The pattern is at column 47 and completely hidden.

FOR REAL PICTURES use cv2.matchTemplate, which does the inner loop in C++, and search in rows and columns.`,
  );
  D.code(
    s,
    `import numpy as np
def score(a, b):                          # 1: the same. Brightness and contrast do not matter
    a, b = a - a.mean(), b - b.mean()
    return (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())
rng = np.random.default_rng(1)
room, thing = rng.uniform(0, 80, (40, 90)), rng.uniform(40, 200, (8, 8))
col, speed, reach = 5, 5, 4               # column of the box, columns per picture, half the window
for t in range(11):
    picture = room.copy()
    picture[10:18, 5 + 6 * t:13 + 6 * t] = thing            # it moves 6 columns per picture
    picture[:, 36:48] = 60                                  # a post stands in front
    picture = picture * (1 + 0.05 * t) + rng.normal(0, 4, picture.shape)      # light, noise
    if t == 0:
        small = picture[10:18, 5:13]                        # cut it out once
        continue
    window = range(max(0, col + speed - reach), min(82, col + speed + reach) + 1)
    s, best = max((score(picture[10:18, c:c + 8], small), c) for c in window)
    if s > 0.6:
        speed, col, reach = best - col, best, 4
    else:
        col, reach = col + speed, reach + 2                 # predict, and look further around
    print(t, "found" if s > 0.6 else "LOST ", "column", col, "score", round(s, 2))`,
    0.6, 1.2, 12.13, 5.5, 14,
  );

  s = D.deep(
    'C3.G21',
    'Text left',
    'Why a correlation filter is fast',
    [
      '**F** is the window after the **Fourier transform**. There, comparing at all places is one product, number by number (⊙). The star turns the sign of the imaginary part.',
      'We want a small peak on the thing in each picture k. **Gₖ** is this answer after the transform.',
      '**H** is the transformed filter that comes closest to it for all pictures.',
      'Turned back, the answer g has its peak at the new place.',
    ],
    `THE CORRELATION FILTER compares at all places of a window at once.
MOSSE (Bolme and others, 2010): the filter minimises the squared difference between the wanted and the real answer over the pictures. In the Fourier domain every frequency can be solved alone, and the solution is this fraction. Small letters stand for pictures, capital letters for their Fourier transforms: g_k is the wanted answer as a picture, a peak on the thing, and G_k its transform. Numerator and denominator are kept as running averages with the rate 0.125.

THE COUNT: a window of 128 x 128 places and a template of 64 x 64 pixels. Direct: 16,384 x 4,096 = 67 million products. With the fast Fourier transform: two transforms of about N log2 N = 16,384 x 14 = 229,000 steps each, and 16,384 products. Together about half a million steps.

WHAT THE FOURIER TRANSFORM ADDS: the picture is treated as if it continued at the other side. So the window is made dark towards its border (a cosine window), otherwise the border gives false patterns.

KCF (2015) uses the same mathematics with several pictures of features at once, and for curved comparisons with a kernel. In the paper the version with the directions of edges (HOG) runs at 172 pictures per second on a computer with four cores, the version with the plain pixels at 154. The KCF of OpenCV, as we used it, takes grey values and colour names.
CSRT is the name in OpenCV for a filter with channel and spatial reliability: it learns which part of the box is really the thing, and is slower.

THE DILEMMA STAYS: the filter is renewed in every picture, so it can slide away. In our 90 films CSRT followed something else 70 times without a word. KCF reports no box when its answer is weak, so this happened only 11 times, but it had no box in 36 percent of the pictures.`,
  );
  eqc(s, 'g21mosse', 5.7, 1.35, 7.03, 1.35, 21);
  big(s, 5.7, 2.95, 2.25, '67 million', 'products, place by place', X.A, 1.35);
  big(s, 8.09, 2.95, 2.25, '½ million', 'steps with the Fourier transform', X.OK, 1.35);
  big(s, 10.48, 2.95, 2.25, '669/s', 'pictures in 2010, on one processor', X.S, 1.35);
  D.txt(s, 'Window of 128 × 128 places, template of 64 × 64 pixels.', { x: 5.7, y: 4.5, w: 7.03, h: 0.4, fontSize: 15.5, color: X.G });
  D.txt(s, 'It also learns what does **not** belong to the thing: the answer there should be zero.', { x: 5.7, y: 5.05, w: 7.03, h: 0.9, fontSize: 18 });
  src(s, cites('bolme2010', 'henriques2015', 'lukezic2018'), 5.7, 6.2, 7.03);

  s = D.deep(
    'C3.G21',
    'Title only',
    'How trackers for one thing are scored',
    null,
    `SCORES
AVERAGE OVERLAP and SUCCESS RATE are used in GOT-10k (2021): all pictures of all films together, without the first one, and only those in which the thing can be seen. Many papers draw the success rate over all limits from 0 to 1. The area under this curve (AUC) is about the average overlap.
PRECISION is used in LaSOT (2019): the middle of the box is less than 20 pixels from the true middle. It depends on the size of the picture.
LONG FILMS: Lukezic and others (2018) count two shares. Tracking precision: of the pictures with an answer, how well does the box fit? Tracking recall: of the pictures in which the thing can be seen, how well was it found? F joins both. When the thing is away, the right answer is no box at all.

OUR RIGHT BOX is a relative of the success rate: at least half of the thing can be seen, the overlap is 0.5 or more, and the shares of the films are averaged, so every film counts the same. A picture without a reported box is not right.
OUR NUMBERS for VitTrack in the 90 films: average overlap ${t['VitTrack/all'].overlap.toFixed(2)}, right box ${t['VitTrack/all'].good.toFixed(2)}, ${t['VitTrack/all'].lost} losses. The first template with the line at 0.6: ${t['keep/all'].overlap.toFixed(2)}, ${t['keep/all'].good.toFixed(2)} and ${t['keep/all'].lost} losses, and no box in ${Math.round(100 * t['keep/all'].no_box)} percent of the pictures.

READ A TABLE IN A PAPER with four questions. Which measure? Which computer? Were the films of the test used to choose the settings? Is a program that says "lost" punished or praised?

FAIR COMPARISON OF TWO TRACKERS: the same films for both. Count only the films in which the results differ. Album and detector, right box at the end: ${m.only_first} films only with the first, ${m.only_second} only with the second. If both were equally good, this would be ${m.only_first + m.only_second} throws of a coin with at most ${m.only_first} heads: p is below 0.0001. The unit is the film. Two pictures of one film are not independent. The errors of our pretend detector are drawn anew for every film.`,
  );
  D.table(
    s,
    [
      ['Score', 'What it counts', 'What it does not see'],
      ['**Average overlap** (AO)', 'IoU of the box, averaged over all pictures', 'one long loss or many short ones'],
      ['**Success rate** (SR)', 'share of the pictures with an IoU above 0.5', 'whether the program knew it'],
      ['**Precision**', 'share with the middle less than 20 pixels away', 'the size of the box'],
      ['**Long films:** precision, recall, F', 'also pictures without the thing: the right answer is no box', 'the time until it is found again'],
      ['**For your robot**', 'losses, time until noticed, error in centimetres', 'other rooms and other things'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.8, 3.83], fs: 17, rowH: [0.48, 0.68, 0.68, 0.68, 0.76, 0.68] },
  );
  D.txt(s, 'Compare two trackers with the same films. Count the films in which only one succeeded, and test this difference.', { x: 0.6, y: 5.6, w: 12.13, h: 0.8, fontSize: 18 });
  src(s, cites('huang2021', 'fan2019', 'lukezic2018long'));

  s = D.deep(
    'C3.G21',
    'Title only',
    'Methods and licences, December 2026',
    null,
    `STATE OF DECEMBER 2026. Names and licences change. Read the licence file of the version that you use. This is no legal advice.

CORRELATION FILTERS are part of the extra modules of OpenCV (Python package opencv-contrib). VitTrack is part of the main module, the network is a file of 0.7 MB from the OpenCV Zoo. Its makers report 4.18 ms on one thread of an Apple M2 with ONNX Runtime.

SAM 2 (Ravi and others) keeps a memory of the last pictures with their masks, and of the picture that a person has marked. Its own page gives 39.5 pictures per second for SAM 2.1 large and 91.2 for tiny, on an A100. DAM4SAM (2025) divides this memory into a part for recent looks and a part that keeps doubles apart.
SAM 3 (November 2025) finds things by words and follows them. The paper gives 30 ms for one single picture (H200). For films it says that the time grows with the number of things, and it shares the work between two H200 for up to ten things. SAM 3.1 (March 2026) handles many things together and is about seven times as fast with 128 things on an H100.

TAPNext++ (2026): 191 pictures per second for 1,024 points on an H100, also over long films, and it finds points again after they were hidden.

POSE: FoundationPose needs a 3D model or some pictures of the thing, colour and depth. About 32 pictures per second on an RTX 3090. Its licence allows research, not products. Point2Pose (2026) follows the pose of unknown things with such points and a depth camera, without a 3D model.

THE YEARLY TEST: votchallenge.net. In 2026: masks, things that change, points, and things described by words.

READ NEXT: Bolme 2010, Matthews 2004, the paper on SAM 2, then the report of the last VOT challenge.`,
  );
  D.table(
    s,
    [
      ['Method', 'Idea', 'Runs on', 'Licence of the code'],
      ['**KCF, CSRT** in OpenCV', 'Correlation filters, a box', 'a normal processor', 'Apache 2.0'],
      ['**VitTrack**, OpenCV Zoo', 'A small network, a box with a score', 'a normal processor', 'Apache 2.0'],
      ['**SAM 2.1, DAM4SAM**', 'Masks with a memory. DAM4SAM keeps doubles apart', 'a graphics card', 'Apache 2.0'],
      ['**SAM 3.1**', 'Words or an example, many things together', 'a strong graphics card', 'own licence of Meta'],
      ['**TAPNext++**', 'Any chosen point, also after a gap', 'a graphics card', 'Apache 2.0'],
      ['**FoundationPose**', 'Place and direction, needs depth', 'a strong graphics card', 'NVIDIA: research only'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.4, 2.43, 2.4], fs: 16, rowH: [0.48, 0.62, 0.62, 0.72, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'The network can have another licence than the code: read both.', { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  src(s, cites('opencv', 'vittrack', 'sam2_code', 'sam21_card', 'videnovic2025', 'sam3_github', 'tapnet_code', 'foundationpose_code'));
};
