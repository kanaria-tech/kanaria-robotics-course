// C3.G20 of deck C3_1: training a network for masks. Called by C3_part1_deck_slides_c.js.
// Numbers: C3/C3_part1_masks_numbers.json (summary). The program on the slide is run by C3/C3_part1_check_code_on_slides.py
const ALL = require('./C3_part1_masks_numbers.json'),
  N = ALL.summary,
  R = N['weight by rule'];

module.exports = async (H) => {
  const { D, X, src, cites } = H;
  let s;
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'C3_part1_eq_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };
  const ch = (w, size) => ALL[`choose/${w}/${size}`].check.cable.iou.toFixed(2);

  s = D.deep(
    'C3.G20',
    'Text left',
    'Two losses for a rare name',
    [
      'The training makes the loss small. Here are two, for a name with few pixels.',
      '**Loss of the names.** pᵢ: the share that pixel i gives to its right name. wᵢ: the weight of this name.',
      '**Overlap loss** of one name. pᵢ: the share for this name. gᵢ: 1 if the pixel has the name, otherwise 0.',
      '**Example:** 100 pixels, one of them cable. The network says “1% cable” everywhere.',
    ],
    `TWO LOSSES
The first formula is the weighted cross entropy. The second one is the soft Dice loss (Milletari and others, 2016, for medical pictures). It is calculated for each name, and the average is added to the first loss.

THE EXAMPLE
Every pixel counts the same: (-ln 0.01 - 99 ln 0.99) / 100 = (4.605 + 0.995) / 100 = 0.056.
Cable counts 50 times: (50 x 4.605 + 0.995) / (50 + 99) = 1.55.
Overlap loss of the cable: 1 - 2 x 0.01 / (100 x 0.0001 + 1) = 0.98.
The plain loss is almost zero. It does push the network towards the cable, but the cable has only one hundredth of the influence on the average. The weight and the overlap loss give it more.

WHAT OUR PROGRAM ADDS to the formula of the overlap loss: it sums over all pixels of the 8 pictures of one step together, it adds 1 above and 1 below, so that a name that is not in the pictures does no harm, and it takes the average of the three names. With the 1, the example gives 1 - 1.02 / 2.01 = 0.49 in place of 0.98, because the example has a single pixel of cable. With hundreds of pixels the 1 hardly matters.

HOW LARGE A WEIGHT? An old rule (Eigen and Fergus, 2015): the middle one of the shares divided by the share of the name. For the share of a name, only the pictures count in which it occurs. In our 320 pictures for the training the cable is in ${R.pictures.cable}. There it covers ${(100 * R.shares.cable).toFixed(2)} percent, the floor ${Math.round(100 * R.shares.floor)} percent, everything else ${Math.round(100 * R.shares.other)} percent. The rule gives the cable a weight of ${Math.round(R.cable)}. We tried 1, 3, 10, 30 and 100 with other pictures of the training rooms, one training each. The IoU of the cable was best with 3 (${ch(3, 'small')} with small and ${ch(3, 'large')} with large pictures). With 100 it was ${ch(100, 'small')} and ${ch(100, 'large')}: more cable found, and much more cable made up. A single training each is a weak basis, so 10 may be as good as 3.

THE OVERLAP LOSS does not need a weight. There are several versions. Sudre and others (2017) compared some with weighted losses of the names on medical pictures. With very rare names the losses of the overlap were less sensitive to the settings, and the steadiest was a version that divides each name by the square of its size (generalised Dice). That is another version than ours, so our own measurement on the slide "What helps against a rare name?" stands alone.`,
  );
  eq('g20ce', 5.7, 1.35, 3.42, 1.35, 20);
  eq('g20dice', 9.31, 1.35, 3.42, 1.35, 18);
  D.table(
    s,
    [
      ['The answer “1% cable everywhere”', 'Loss', 'What it says'],
      ['Every pixel counts the same', '[[a|0.06]]', 'almost perfect'],
      ['The cable counts 50 times', '[[k|1.55]]', 'a large mistake'],
      ['Overlap loss of the cable', '[[k|0.98]]', '1 is the worst value'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [3.73, 1.1, 2.2], fs: 17, rowH: [0.5, 0.5, 0.5, 0.5] },
  );
  D.txt(s, 'The first loss gives the cable little influence, the other two more.', { x: 5.7, y: 5.25, w: 7.03, h: 0.5, fontSize: 18.5 });
  src(s, cites('milletari2016', 'eigen2015', 'sudre2017'), 5.7, 6.3, 7.03);

  s = D.deep(
    'C3.G20',
    'Title only',
    'A complete training in 23 lines',
    null,
    `CODE
The program needs PyTorch and nothing else. It makes its own pictures: a wall, a floor with a colour, and a thin cable that is a little darker than the floor. It trains the same small network twice and is finished after a few seconds.

WHAT IT PRINTS (December 2026, PyTorch 2.16, on the processor; the last digits can differ on another computer):
1.0 right 0.991 IoU ['1.00', '0.99', '0.00']
10.0 right 0.983 IoU ['1.00', '0.97', '0.31']
The names stand in the order wall, floor, cable. With the weight 1 the network has more right pixels and finds no cable at all. With the weight 10 it finds the cable, and it also makes some up.

LINES TO TALK ABOUT
y has one number for each pixel: that is the label.
net(x) gives three numbers for each pixel. argmax(1) takes the name with the largest one.
dilation: the layer looks at pixels that are 2 or 4 places apart, so it sees more of the picture without a smaller picture inside.
iou counts right pixels, divided by all pixels that have the name in the answer or in the truth.

TRY: set the weight to 100. Add a second cable. Make the cable as dark as the floor (0.0 in place of 0.2) and see that no loss helps when there is nothing to see.

FOR REAL PICTURES take a U-Net, a network that has already learned from other pictures, and a test with new rooms.`,
  );
  D.code(
    s,
    `import torch, torch.nn as nn, torch.nn.functional as F
def pictures(n):                          # n pictures, 64 x 48. Names: 0 wall, 1 floor, 2 cable
    x, y = torch.rand(n, 3, 48, 64) * 0.4, torch.zeros(n, 48, 64, dtype=torch.long)
    x[:, :, 16:] += 0.2 + 0.4 * torch.rand(n, 3, 1, 1)            # each floor has its own colour
    y[:, 16:], rows = 1, torch.arange(19, 46)
    for i in range(n):
        line = (torch.randint(5, 28, ()) + torch.rand(()) * (rows - 16)).long()
        x[i, :, rows, line] -= 0.2                                # the cable is a little darker
        y[i, rows, line] = 2
    return x, y
layer = lambda a, b, d: [nn.Conv2d(a, b, 3, padding=d, dilation=d), nn.ReLU()]
for weight in (1.0, 10.0):                # how much a mistake at the cable counts
    torch.manual_seed(0)
    net = nn.Sequential(*layer(3, 16, 1), *layer(16, 16, 2), *layer(16, 16, 4), nn.Conv2d(16, 3, 1))
    step = torch.optim.Adam(net.parameters(), lr=0.005)
    for _ in range(200):
        x, y = pictures(8)
        loss = F.cross_entropy(net(x), y, weight=torch.tensor([1.0, 1.0, weight]))
        step.zero_grad(), loss.backward(), step.step()
    x, y = pictures(100)                  # new pictures for the test
    said = net(x).argmax(1)
    iou = [((said == k) & (y == k)).sum() / ((said == k) | (y == k)).sum() for k in range(3)]
    print(weight, "right %.3f" % (said == y).float().mean(), "IoU", ["%.2f" % v for v in iou])`,
    0.6, 1.15, 12.13, 5.7, 14,
  );

  s = D.deep(
    'C3.G20',
    'Title only',
    'How we trained, and what it does not prove',
    null,
    `FOR READERS WHO WANT TO REPEAT IT
The programs are C3_part1_masks_rooms.py (rooms and labels) and C3_part1_masks_training.py (trainings and tests). All single results are in C3_part1_masks_numbers.json. C3_part1_masks_table.py calculates the medians and tests from them. "C3_part1_masks_training.py all into=FOLDER" starts from the beginning in a new folder and leaves the results of the course as they are.

THE NETWORK: a U-Net (Ronneberger and others, 2015) with four steps down and four up, 16 to 128 channels, 923,043 numbers. AdamW, the step size rises to 0.002 and falls again. 1,000 steps of 8 pictures. Pictures are mirrored, and their brightness changes by a factor of 0.6 to 1.3. No pretrained numbers.

WHAT A RANDOM START DECIDES: the first numbers of the network, which pictures come in which step, and how they are mirrored and made lighter or darker.
With 5, 20 or 80 pictures it also decides which pictures are taken. The 320 pictures of eight rooms are the same set for all starts, so the comparison of the losses always learns from the same pictures.
In the measurement with one room, the start also decides which room. Room and start change together there. So we trained the eight single rooms with 320 pictures once more, each with another start: the same three rooms were weak again, and two starts in the same room differed by ${Math.max(...N.cross.first.map((v, i) => Math.abs(v - N.cross.second[i]))).toFixed(2)} at most. The room matters more than the start.

PAIRS: two trainings with the same start belong together. They begin with the same numbers and have the same order of chance. So we look at the eight differences inside the pairs, as with two programs that get the same parcels (C2.G19) or two robots that get the same places on the table (D2.G23).
THE TEST: if the two ways were equally good, each of the eight differences could just as well have the other sign. This gives 2 x 2 x ... x 2 = 256 combinations of signs. We count how many of them have an average difference at least as large as the real one. If one way is better in all eight pairs, these are 2 of 256, p = 0.008. It cannot become smaller with eight pairs. We made about a dozen such comparisons for these slides, so a single p of 0.05 would mean little.

THE UNIT of the test is a pair of trainings, and the four test rooms are the same for all. Another set of rooms can give other numbers. We have not measured this.

OWN ROOM, eight trainings each, IoU of the floor in the living room, tested with 80 pictures that were not used:
the network of the eight rooms as it is: ${N['own/eight rooms/0'].floor.median.toFixed(2)}
5 pictures of the living room more, 5 seconds: ${N['own/eight rooms/5'].floor.median.toFixed(2)}
20 more: ${N['own/eight rooms/20'].floor.median.toFixed(2)}
from zero with 5 pictures: ${N['own/zero/5'].floor.median.toFixed(2)}, with 20: ${N['own/zero/20'].floor.median.toFixed(2)}`,
  );
  D.table(
    s,
    [
      ['', 'What we did', 'Why'],
      ['**Network**', 'A U-Net with 0.9 million numbers, from zero', `Trained in ${Math.round(N.seconds.small)} s (small) or ${Math.round(N.seconds.large)} s (large pictures)`],
      ['**Training**', '1,000 steps of 8 pictures, mirrored, lighter and darker', 'The same number of steps for all'],
      ['**Repeats**', 'Eight random starts, all eight shown', 'One good training can be luck'],
      ['**Settings**', 'Chosen with other pictures of the training rooms', 'The new rooms stay unseen'],
      ['**Test**', '400 pictures from four new rooms', 'The robot will drive in new rooms'],
      ['**Difference**', 'Eight pairs, all 256 combinations of signs', 'p = 2 / 256 = 0.008 is the smallest possible value'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.7, 5.1, 5.33], fs: 17, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**It proves nothing about** real cameras, large networks, or networks that have already seen millions of pictures. Repeat the test with your own rooms.', { x: 0.6, y: 5.6, w: 12.13, h: 0.8, fontSize: 18 });

  s = D.deep(
    'C3.G20',
    'Title only',
    'Networks for masks, December 2026',
    null,
    `STATE OF DECEMBER 2026. Speeds are from the papers, each with another computer and other pictures. They cannot be compared with each other.

U-NET (2015) and FCN (2015) are the basis: a way down to the meaning, a way up to the pixels. Small versions run on every computer.
PIDNET (2023): three branches for details, for the large picture and for borders. 78.6 percent mean IoU on street pictures at 93.2 pictures per second (RTX 3090). Code under the MIT licence.
MASK2FORMER (2022): one design for all three kinds of masks (names, things, both). Most of the code is under the MIT licence. Its pages have been archived since January 2025: no more corrections.
EOMT (2025): a plain vision transformer makes masks without extra parts. In the large version 128 pictures per second against 29 for the design before it (H100). MIT licence. A version for films, VidEoMT (2026), reaches up to 160 pictures per second there.
DINOV3 (2025): trained without labels. You add a small last layer for your own names. It has its own licence: read it before you sell something.
SAM 3 (November 2025) and 3.1 (March 2026): masks for words, clicks or examples. SAM 3 needs 30 ms for one picture with more than 100 things on an H200. Own licence.

WHICH ONE FOR A ROBOT? Few names and one kind of place: a small network of your own. Many names, or names that change: a large one, on a strong computer. Often both: the large one proposes the labels, the small one drives.

READ NEXT: Long 2015, Ronneberger 2015, then Kerssies 2025.`,
  );
  D.table(
    s,
    [
      ['Network', 'Idea', 'Speed in the paper', 'Licence of the code'],
      ['**U-Net** 2015', 'Down to the meaning, up to the pixels', 'small versions run everywhere', 'many versions'],
      ['**PIDNet** 2023', 'Branches for details, meaning, borders', '93/s, RTX 3090', 'MIT'],
      ['**Mask2Former** 2022', 'One design for names and things', '', 'mostly MIT, archived'],
      ['**EoMT** 2025', 'A plain transformer, no extra parts', '128/s, H100', 'MIT'],
      ['**DINOv3** 2025', 'Learned without labels, a good start', '', 'own licence of Meta'],
      ['**SAM 3.1** 2026', 'Masks for words, clicks or examples', '30 ms, H200 (SAM 3)', 'own licence of Meta'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 4.5, 2.73, 2.5], fs: 16.5, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**With few names, a small network of your own is often enough.** The large ones help to make the labels.', { x: 0.6, y: 5.6, w: 12.13, h: 0.5, fontSize: 18 });
  src(s, cites('ronneberger2015', 'xu2023pidnet', 'cheng2022', 'kerssies2025', 'simeoni2025', 'sam3_github'));
};
