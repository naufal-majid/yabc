# Yet Another Binary Code (YABC)

![version](https://img.shields.io/badge/version-0.0.0.0.1-blue)
![purpose](https://img.shields.io/badge/purpose-unclear-yellow)
![production ready](https://img.shields.io/badge/production%20ready-please%20no-red)

> Because binary was apparently too easy.

YABC is a binary encoding format that transforms ordinary bits into unnecessarily complicated representations.

---

## Features

- Supports binary data 
- Makes debugging harder 
- Introduces avoidable complexity 
- Solves no known problem 

---

## Installation

```bash
git clone https://github.com/naufal-majid/yabc.git
cd yabc
pip install .
```

That's it. You have now installed something you didn't need, congrats.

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

## Usage

```bash
# Encode
yabc encode "Hello"

# Decode
yabc decode "NYNNYNNNNYYNNYNYNYYNYYNNNYYNYYNNNYYNYYYY"
```

Typical workflow:

```
you         → yabc encode "Hello"    → NYNNYNNNNYYNNYNYNYYNYYNNNYYNYYNNNYYNYYYY
you         → yabc decode "NYNNYNNNNYYNNYNYNYYNYYNNNYYNYYNNNYYNYYYY"  → Hello
your friend → "why"
you         → "why not"
```

---


## Design Goals

| Goal                   | Status       |
|------------------------|--------------|
| Fast                   | nah          |
| Efficient              | nah          |
| Easy to understand     | nah          |
| Funny                  | I guess      |
| Technically functional | Of course    |

---

## Why?

Because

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
Unfortunately, yes. It's even in my portfolio.

**Should I use this in production?**
Please don't.

---

## Roadmap

- [Y] Make binary harder
- [ ] Make binary even harder
- [ ] Understand why this was made
- [ ] Regret everything

---

## Contributing

Feel free to contribute. Just know that you are making a conscious choice to do so.

---

## License

Do whatever you want. This project has enough problems already.
If someone has already done this, I'm terribly sorry
