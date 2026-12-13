# Module 20: Test Cases for Pen, Water Bottle, Moon, Metro Card & Amazon Payment Gateway

---

## 1. Test Cases for a PEN
| TC ID | Category | Test Case Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_PEN_01` | Functional | Write on standard A4 paper with steady pressure | Smooth, continuous ink flow without skipping or blotching |
| `TC_PEN_02` | Usability | Hold pen for 15 minutes continuous writing | Grip feels comfortable; no sharp edges or hand slip |
| `TC_PEN_03` | Negative | Write on glossy plastic / wet paper / upside down | Observe expected ink behavior; verify ink does not leak from barrel |
| `TC_PEN_04` | Durability | Drop pen from desk height (1 meter) onto floor 5 times | Body/nib does not crack; pen still writes normally |
| `TC_PEN_05` | Mechanism | Click retractable button / attach-detach cap 100 times | Click mechanism locks smoothly; cap stays secure |
| `TC_PEN_06` | Boundary | Write continuously until refill is empty | Ink lasts up to rated meterage without sudden mid-refill drying |

---

## 2. Test Cases for a WATER BOTTLE
| TC ID | Category | Test Case Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_BOT_01` | Functional | Fill bottle to marked capacity (1000 ml) and close cap | Bottle holds full 1000 ml without overflow |
| `TC_BOT_02` | Negative / Leak | Turn sealed bottle upside down and shake for 30 seconds | Zero water leakage from cap threads or gasket |
| `TC_BOT_03` | Thermal / Boundary | Fill with hot water (80°C) or ice water (0°C) | Food-grade material does not warp, crack, or leach odor; insulated wall holds temp |
| `TC_BOT_04` | Durability | Drop half-filled bottle from waist height (1 meter) | No cracks, dents causing leaks, or broken cap |
| `TC_BOT_05` | Usability | Open/close cap with one hand; drink from spout | Smooth threading; controlled pour without spilling |
| `TC_BOT_06` | Safety | Inspect recycling/BPA-free label and inner surface | BPA-free marking present; smooth interior easy to clean |

---

## 3. Test Cases for the MOON
| TC ID | Category | Test Case Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_MOON_01` | Functional | Observe lunar cycle phases over 29.5 days | Transitions cleanly: New Moon -> Waxing -> Full -> Waning -> New |
| `TC_MOON_02` | Integration | Verify gravitational pull effect on Earth's ocean tides | High/low tides align with lunar position (Spring tides at Full/New Moon) |
| `TC_MOON_03` | Physical / Visibility | Verify sunlight reflection visibility at night (clear sky) | Visible illuminated surface matches predicted phase & rise/set time |
| `TC_MOON_04` | Boundary | Measure orbital distance at Perigee (~356,500 km) vs Apogee (~406,700 km) | Apparent angular size varies noticeably; orbit remains stable |
| `TC_MOON_05` | Alignment | Verify Lunar & Solar Eclipse conditions (Sun-Earth-Moon alignment) | Earth shadow falls on Moon during lunar eclipse; Moon blocks Sun in solar eclipse |
| `TC_MOON_06` | Environment | Check surface gravity (~1.62 m/s², 1/6th of Earth) & atmosphere | Objects fall at 1.62 m/s²; vacuum prevents sound propagation |

---

## 4. Test Cases for a METRO CARD
| TC ID | Category | Test Case Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_METRO_01` | Functional (Tap-In/Out) | Tap valid card with ₹100 balance at Entry & Exit AFC gates | Entry gate opens; Exit deducts exact fare for distance traveled & opens |
| `TC_METRO_02` | Boundary (Low Balance) | Tap-in with balance exactly equal to minimum fare vs ₹1 below minimum | Minimum balance allows entry; below-minimum triggers "Insufficient Balance" alert & gate stays closed |
| `TC_METRO_03` | Negative (Expired/Blocked) | Tap an expired, hotlisted, or damaged RFID card | Gate stays closed with red indicator and error message |
| `TC_METRO_04` | State Transition | Tap-in at Station A without tapping out, then attempt tap-in again | System rejects duplicate entry ("Already Checked In" / penalty rule applied) |
| `TC_METRO_05` | Recharge | Top up card via kiosk/UPI/counter and tap at balance checker | Updated balance reflects immediately |
| `TC_METRO_06` | Performance | Tap card on NFC reader and measure gate response time | Gate opens within < 1 second |

---

## 5. Test Cases for AMAZON PAYMENT GATEWAY
| TC ID | Category | Test Case Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC_APG_01` | Functional (Valid Card/UPI) | Pay order total using valid Credit/Debit Card + correct OTP/3DS | Payment authorized, order confirmed, confirmation email/SMS sent |
| `TC_APG_02` | Negative (Invalid CVV/OTP) | Enter wrong CVV, expired card date, or wrong OTP | Payment declined with clear message; no amount debited; order not placed |
| `TC_APG_03` | Boundary | Checkout with ₹1.00 minimum vs maximum single-transaction limit | Valid limits processed; exceeding bank/gateway cap declined cleanly |
| `TC_APG_04` | Resilience (Network Drop) | Simulate network disconnect during 3DS/OTP redirect | Transaction either completes idempotently or auto-reverses; **no double charge** |
| `TC_APG_05` | Security | Inspect HTTPS/TLS, masked card digits (`**** 1234`), no CVV stored | Full card/CVV never logged or stored in plain text (PCI-DSS compliant) |
| `TC_APG_06` | Integration (Refund/Cancel) | Cancel paid order and verify refund initiation | Refund status shows Initiated -> Credited back to original payment method |
