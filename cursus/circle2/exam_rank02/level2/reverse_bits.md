# reverse_bits（function）

## 問題文

```
Assignment name  : reverse_bits
Expected files   : reverse_bits.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that takes a byte, reverses the order of its bits, and
returns the result.

Example: 00100110 becomes 01100100

Your function must be declared as follows:

unsigned char	reverse_bits(unsigned char octet);
```

### 日本語訳

1バイトを受け取り、ビットの並びを逆にして返す関数を書け。

例：00100110 は 01100100 になる。

## 解答

`unsigned char reverse_bits(unsigned char octet);` — ビット順を反転する（`00100110` → `01100100`）。

```c
unsigned char	reverse_bits(unsigned char octet)
{
	unsigned char	res;
	int				i;

	res = 0;
	i = 0;
	while (i < 8)
	{
		res = (res << 1) | (octet & 1);
		octet >>= 1;
		i++;
	}
	return (res);
}
```
