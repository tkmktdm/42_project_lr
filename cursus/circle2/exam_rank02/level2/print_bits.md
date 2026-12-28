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

## 解説

**考え方：** i 番のビットを一番下まで右にずらし、`& 1` で一番下の1ビットだけを取り出す。7番から0番へ順に出す。

`if ((octet >> i) & 1)` は2つの部品でできている。

- **`octet >> i`（右シフト）：** ビットを右に i 個ずらす。はみ出した右側は消え、左側には 0 が入る。i 番にあったビットが一番下（0番）に来る
- **`& 1`（ビットごとの AND）：** `1` は `00000001`。両方が 1 の桁だけ 1 になるので、一番下以外は全部 0 になる。結果は 0 か 1
- **`if (...)`：** 0 なら偽、1 なら真。だから `"1"` か `"0"` を選べる

`octet = 5`（`00000101`）のとき：

| i | `octet >> i` | `& 1` | 出すもの |
|---|---|---|---|
| 7 | `00000000` | 0 | `0` |
| 6 | `00000000` | 0 | `0` |
| 5 | `00000000` | 0 | `0` |
| 4 | `00000000` | 0 | `0` |
| 3 | `00000000` | 0 | `0` |
| 2 | `00000001` | 1 | `1` |
| 1 | `00000010` | 0 | `0` |
| 0 | `00000101` | 1 | `1` |

→ `00000101`

**なんで？**

- **`&` と `&&` の違いは？** `&&` は「両方とも 0 以外か」を見て、答えは 0 か 1 だけ。`&` は1桁ずつ AND する。ここで `&&` と書くと、`octet >> i` が 0 以外なら全部 1 になってしまう（`00000010 && 1` は 1）
- **`(octet >> i)` にカッコがあるのは？** 読みやすさのため。C では `>>` のほうが `&` より先に計算されるので、外しても同じ意味になる
- **7 から始めるのは？** 1バイトは 0番〜7番の8ビット。上の桁から出すので 7 から
- **`unsigned char` なのは？** 0〜255 の1バイト。符号を気にせずにずらせる
