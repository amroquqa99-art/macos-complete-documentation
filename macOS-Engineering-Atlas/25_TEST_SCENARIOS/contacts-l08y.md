# Contacts print reference fixtures — not run

Use synthetic contacts and PDF preview, never real directory data. Record build, locale, printer driver and paper dimensions.

| Fixture | Expected documented behavior |
|---|---|
| Y1 Select cards with and without postal addresses | Labels and envelopes omit addressless cards |
| Y2 Choose custom label sheet and postal-code sort | Layout and ordering controls available; geometry unmeasured |
| Y3 Select all addresses vs work address | Envelope output follows selected address scope |
| Y4 Enable return address with missing My Card address | Return address requires personal card address |
| Y5 Select list attributes and PDF export | Inspect selected fields; PDF geometry unmeasured |
| Y6 Attempt print from synthetic network directory | Direct printing unavailable; copy requires explicit action |

No Mac execution or pixel measurements. Candidate implementation should validate dimensions, preview disclosure and avoid implicit directory copying.
