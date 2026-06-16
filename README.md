# Yet Another Binary Code (YABC)

![version](https://img.shields.io/badge/version-0.0.0.0.1-blue)
![purpose](https://img.shields.io/badge/purpose-unclear-yellow)
![production ready](https://img.shields.io/badge/production%20ready-please%20no-red)

> Because binary was apparently too easy.

YABC is a binary encoding format that transforms ordinary bits into unnecessarily complicated representations.

---

## Features

- Supports binary data ✅
- Makes debugging harder ✅
- Introduces avoidable complexity ✅
- Solves no known problem ✅

---

## Installation

```bash
git clone https://github.com/yourusername/yabc.git
cd yabc
pip install .
```

That's it. You have now installed something you didn't need.

---

## Usage

```bash
# Encode
yabc encode "Hello"

# Decode
yabc decode "NYNNYNNN..."
```

Typical workflow:

```
you         → yabc encode "Hello"    → NYNNYNNNNYYNNYNYNYYNYYYYN...
your friend → yabc decode "NYNN..."  → Hello
your friend → "why"
you         → "why not"
```

---

## Example

Traditional binary:

```
A  →  01000001
```

YABC (v0.0.0.0.1):

```
A  →  01000001  →  NYNNNNNY
```

Encoding rules:

```
0 → N
1 → Y
```

So every bit becomes a letter. Every byte becomes eight letters nobody asked for.

---

## Design Goals

| Goal                   | Status |
|------------------------|--------|
| Fast                   | ❌     |
| Efficient              | ❌     |
| Easy to understand     | ❌     |
| Funny                  | ✅     |
| Technically functional | ✅     |

---

## Why?

People kept asking: *"Why?"*

This project was created to answer: *"Why not?"*

---

## Performance

Benchmarks indicate YABC is slower than doing absolutely nothing.

Further optimization is planned. Actually, no it's not.

---

## Security

YABC should not be considered secure.

- If you need security, use actual cryptography.
- If you need confusion, use YABC.

---

## FAQ

**Why was this created?**
Curiosity. Also boredom.

**Does it improve storage efficiency?**
No.

**Does it improve security?**
Also no.

**Is this a serious project?**
Unfortunately, yes.

**Should I use this in production?**
Please don't.

---

## Roadmap

- [x] Make binary harder
- [ ] Make binary even harder
- [ ] Understand why this was made
- [ ] Regret everything

---

## Contributing

Feel free to contribute. Just know that you are making a conscious choice to do so.

---

## License

Do whatever you want. This project has enough problems already.
