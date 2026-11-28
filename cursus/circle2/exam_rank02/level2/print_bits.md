# print_bits（function / write）

## 問題文

```
Assignment name  : print_bits
Expected files   : print_bits.c
Allowed functions: write
--------------------------------------------------------------------------------

Write a function that displays the 8 bits of a byte in binary, starting from
the most significant bit, without a newline at the end.

Example: 2 is displayed as 00000010

Your function must be declared as follows:

void	print_bits(unsigned char octet);
```

### 日本語訳

1バイトの8ビットを、上位ビットから順に2進数で表示する関数を書け。最後に改行は付けない。

例：2 は 00000010 と表示される。

## 解答

`void print_bits(unsigned char octet);` — 8 ビットを上位から出力する（2 → `00000010`、改行なし）。

```c
#include <unistd.h>

void	print_bits(unsigned char octet)
{
	int	i;

	i = 7;
	while (i >= 0)
	{
		if ((octet >> i) & 1)
			write(1, "1", 1);
		else
			write(1, "0", 1);
		i--;
	}
}
```
