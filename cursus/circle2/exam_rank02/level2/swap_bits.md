# swap_bits（function）

## 問題文

```
Assignment name  : swap_bits
Expected files   : swap_bits.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that swaps the upper 4 bits and the lower 4 bits of a byte,
and returns the result.

Example: 01000001 becomes 00010100

Your function must be declared as follows:

unsigned char	swap_bits(unsigned char octet);
```

### 日本語訳

1バイトの上位4ビットと下位4ビットを入れ替えて返す関数を書け。

例：01000001 は 00010100 になる。

## 解答

`unsigned char swap_bits(unsigned char octet);` — 上位4ビットと下位4ビットを入れ替える。

```c
unsigned char	swap_bits(unsigned char octet)
{
	return ((octet >> 4) | (octet << 4));
}
```
