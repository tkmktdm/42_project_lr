# is_power_of_2（function）

## 問題文

```
Assignment name  : is_power_of_2
Expected files   : is_power_of_2.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that returns 1 if the given number is a power of 2, and 0
otherwise.

Your function must be declared as follows:

int	is_power_of_2(unsigned int n);
```

### 日本語訳

渡された数が 2 のべき乗なら 1、そうでなければ 0 を返す関数を書け。

## 解答

`int is_power_of_2(unsigned int n);` — 2のべき乗なら 1、違えば 0。

```c
int	is_power_of_2(unsigned int n)
{
	return (n != 0 && (n & (n - 1)) == 0);
}
```

`n & (n - 1)` は一番下の 1 ビットを消す。2のべき乗は 1 ビットしか立っていないので 0 になる。
