# ft_list_foreach（function）

## 問題文

```
Assignment name  : ft_list_foreach
Expected files   : ft_list_foreach.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that applies the function f to the data of every element of
a list, in order.

The following header is provided (ft_list.h):

typedef struct s_list
{
    struct s_list   *next;
    void            *data;
}   t_list;

Your function must be declared as follows:

void	ft_list_foreach(t_list *begin_list, void (*f)(void *));
```

### 日本語訳

リストのすべての要素の data に、順番に関数 f を適用する関数を書け。

構造体は ft_list.h で与えられる（next と data を持つ）。

## 解答

`void ft_list_foreach(t_list *begin_list, void (*f)(void *));` — 各要素の data に f を適用する。

```c
#include "ft_list.h"

void	ft_list_foreach(t_list *begin_list, void (*f)(void *))
{
	while (begin_list)
	{
		f(begin_list->data);
		begin_list = begin_list->next;
	}
}
```

（`ft_list.h` は Level 3 の ft_list_size と同じ。`next` と `data` を持つ構造体）

## 解説

**考え方：** ft_list_size と同じ進み方。`n++` の代わりに、中身を `f` に渡す。

`1 → 2 → 3 → NULL` のとき：

| 今の箱 | すること |
|---|---|
| 1 | `f(1)` → 次へ |
| 2 | `f(2)` → 次へ |
| 3 | `f(3)` → 次へ |
| NULL | 終わり |

**なんで？**

- **`void (*f)(void *)` って何？** 「関数を受け取る」という書き方。`f` という名前で、void * を1つ受け取る関数が入ってくる
- **`f` の中身は書かなくていい？** 書かなくていい。採点側の main が用意して渡してくる。こちらは呼ぶだけ
