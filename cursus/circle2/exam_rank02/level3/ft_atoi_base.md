# ft_atoi_base（function）

## 問題文

```
Assignment name  : ft_atoi_base
Expected files   : ft_atoi_base.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that converts a string written in a given base (from 2 to 16)
to an int, and returns it.

The digits are "0123456789abcdef". Uppercase letters "ABCDEF" are accepted
too. A '-' sign is only valid as the first character of the string.

Your function must be declared as follows:

int	ft_atoi_base(const char *str, int str_base);
```

### 日本語訳

指定された基数（2〜16）で書かれた文字列を int に変換して返す関数を書け。

数字は "0123456789abcdef"。大文字の "ABCDEF" も受け付ける。
'-' は文字列の先頭にあるときだけ有効。

## 解答

`int ft_atoi_base(const char *str, int str_base);` — 基数 2〜16。数字は `0-9a-f`（大文字の `A-F` も可）。先頭の `-` に対応する。

```c
int	val(char c)
{
	if (c >= '0' && c <= '9')
		return (c - '0');
	if (c >= 'a' && c <= 'f')
		return (c - 'a' + 10);
	if (c >= 'A' && c <= 'F')
		return (c - 'A' + 10);
	return (99);
}

int	ft_atoi_base(const char *str, int str_base)
{
	int i = 0;
	int sign = 1;
	int res = 0;

	if (str[i] == '-')
	{
		sign = -1;
		i++;
	}
	while (val(str[i]) < str_base)
	{
		res = res * str_base + val(str[i]);
		i++;
	}
	return (res * sign);
}
```

## 解説

**考え方：** ft_atoi の `res * 10 + 数字` の 10 を、`str_base` に変えただけ。

`"1a"` を16進で読むとき：

| 文字 | val の答え | 計算 | res |
|---|---|---|---|
| `1` | 1 | 0 × 16 + 1 | 1 |
| `a` | 10 | 1 × 16 + 10 | 26 |

**なんで？**

- **`val` は何をしている？** 1文字を数字に直す。`'0'〜'9'` は 0〜9、`'a'〜'f'` は 10〜15
- **`return (99);` は？** 数字ではない文字の印。base は最大16なので、99 なら必ず while が止まる。文字列の終わりの `\0` もここに入る
- **`val(...) < str_base` は？** 2進のときに `2` が来たら止める、という意味にもなる
