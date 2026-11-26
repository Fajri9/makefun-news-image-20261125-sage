# Editorial layout and validation

This entry uses a two-by-two reading order: diplomacy, peace, climate, economy.
Each card has a numbered category, the full supplied headline, and a separate
context line. A consistent divider separates the headline from its context.
The summary is a distinct closing line below all four cards.

The square format uses a 1024-pixel canvas with 48-pixel outside margins.
Matplotlib draws vector text and shapes directly into the final raster.
The four requested category colors establish visual grouping; white type
and a quiet cream background keep the page legible without decorative images.
The fixed date describes the supplied news brief, not the generator run date.

Line wrapping preserves every word and punctuation mark. Hyphenated phrases
are not split internally. The renderer measures the actual headline and
context bounds and rejects overflow. A second bounds check ensures no text
extends beyond the image. Output does not use tight bounding-box cropping,
which could otherwise change the required dimensions.

The local PNG is rendered first; the same bytes are written to the requested
output directory. This keeps the preview and submission artifact identical.
The generator uses neither network access nor random state. The validation
script checks the expected four stories, dimensions, PNG decoding, ownership
declaration, output identity, and repeat-render SHA-256 identity.

Public-repository checks and transcript coverage must be obtained from the
official current bounty pre-check. Local tests do not substitute for that
service. Submission identifiers and claim codes are recorded only from an
actual service receipt.
