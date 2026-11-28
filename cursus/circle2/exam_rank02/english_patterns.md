# subject の英語の読み方

subject の英語は、**同じ型の文が何度も出てくる**。文の型と、よく出る単語50個ほどを覚えれば読める。

---

## 1. 読み方のコツ：文を「かたまり」で切る

英語は**前から順番に**、かたまりごとに意味を取る。日本語の順番に並べ替えない。

```
Write a program / that takes a string / and displays its first word.
プログラムを書け / （それは）文字列を受け取り / その最初の単語を表示する
```

```
If the number of parameters is not 1, / the program displays a newline.
もし引数の数が1でなければ / プログラムは改行を表示する
```

- `that` / `which` が出たら「（それは）〜する」と前の名詞の説明が始まる
- `,`（カンマ）でいったん区切って読む
- `and` は「そして」、`or` は「または」

---

## 2. 文の型（これだけで subject の8割）

### 型A：何を作るか（1行目に必ずある）

| 英語 | 意味 |
|------|------|
| `Write a program that ...` | 〜するプログラムを書け（**main を書く**） |
| `Write a function that ...` | 〜する関数を書け（**main は書かない**） |
| `Reproduce the behavior of the function X` | 関数 X と同じ動きを作れ |
| `... that takes a string / two strings / an int` | 文字列を1つ / 2つ / int を受け取る |
| `... and displays ...` | そして〜を表示する |
| `... and returns ...` | そして〜を返す |

### 型B：もし〜なら（例外条件）

| 英語 | 意味 |
|------|------|
| `If A, B.` | もし A なら B |
| `If A, or if C, B.` | もし A、または C なら B |
| `If A, the program displays a newline.` | もし A ならプログラムは改行を表示する |
| `If A, just display / simply display X.` | もし A なら X を表示するだけ |
| `Otherwise, ...` | そうでなければ〜 |

### 型C：〜とする（定義）

| 英語 | 意味 |
|------|------|
| `A "word" is defined as ...` | 「単語」とは〜のことである |
| `A is a part of a string delimited by B` | A は B で区切られた文字列の一部 |
| `X becomes Y` | X は Y になる |

### 型D：〜しなくてよい・〜は来ない

| 英語 | 意味 |
|------|------|
| `You don't have to handle ...` | 〜に対応しなくてよい |
| `... will not be tested` | 〜はテストされない |
| `... will always be ...` | 〜はいつも〜である（チェック不要） |
| `You can assume that ...` | 〜と考えてよい |
| `There won't be any ...` | 〜は来ない |

### 型E：〜しなければならない

| 英語 | 意味 |
|------|------|
| `must` | 〜しなければならない |
| `must be declared as follows:` | 次のように宣言しなければならない（プロトタイプ） |
| `must be preserved` / `must remain` | 残さなければならない |

---

## 3. よく出る単語

### 動詞（何をするか）

| 英語 | 意味 | 英語 | 意味 |
|------|------|------|------|
| write | 書く | display / print | 表示する |
| take | 受け取る | return | 返す |
| convert | 変換する | replace | 置き換える |
| reverse | 逆にする | sort | 並べ替える |
| remove | 取り除く | allocate | （メモリを）確保する |
| fill | 埋める | apply | 適用する |
| count | 数える | split | 分割する |
| skip | 飛ばす | repeat | 繰り返す |

### 名詞（何を）

| 英語 | 意味 | 英語 | 意味 |
|------|------|------|------|
| string | 文字列 | character | 文字 |
| word | 単語 | letter | アルファベット |
| number | 数 | integer | 整数 |
| parameter / argument | 引数 | array | 配列 |
| list / element | リスト / 要素 | pointer | ポインタ |
| newline | 改行 | space / tab | スペース / タブ |
| result | 結果 | base | 基数（16進の16など） |
| uppercase / lowercase | 大文字 / 小文字 | the rest | 残り |

### 形容詞・その他

| 英語 | 意味 | 英語 | 意味 |
|------|------|------|------|
| first / last | 最初の / 最後の | each / every | それぞれの / すべての |
| both | 両方 | either | どちらか |
| same | 同じ | different | 違う |
| positive | 正の | negative | 負の |
| strictly positive | 1以上 | null | 0 |
| ascending | 小さい順 | descending | 大きい順 |
| consecutive | 連続した | in the order | 〜の順番で |
| without doubles | 重複なし | in-place | その場で（新しく作らない） |
| beginning / end | 先頭 / 末尾 | between | 〜の間 |
| exactly | ちょうど | only | 〜だけ |
| followed by | その後に〜が続く | instead | 代わりに |

---

## 4. 練習：全部区切って読んでみる

```
Write a program / that takes two strings / and displays, / without doubles, /
the characters / that appear in both strings, / in the order / they appear in the first one.
```

→ プログラムを書け / 2つの文字列を受け取り / 表示する / 重複なしで /
文字を / 両方の文字列に出てくる / 順番で / 1つ目の中に出てくる

→ **「両方にある文字を、1つ目の順番で、重複なしに表示する」**（inter）

```
If either a or b is null, / lcm is equal to 0.
```

→ もし a か b のどちらかが 0 なら / lcm は 0 に等しい（lcm）

```
Your function must return / a pointer to the first element / of the sorted list.
```

→ 関数は返さなければならない / 最初の要素へのポインタを / 並べ替えたリストの（sort_list）
