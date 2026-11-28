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
