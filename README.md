# ともしびキャッチ

夜空から降ってくる灯（ともしび）を集めて、町を明るくするスマホ向けミニゲーム。
Claude・ChatGPT・Gemini・Grok を擬人化したドット絵キャラから1人選んで遊ぶ。

**遊ぶ → https://akari-to-asobi.github.io/akari-catch/**　／　**開発日誌 → https://akari-to-asobi.github.io/akari-catch/diary/**

絵・効果音・プログラムは、すべてClaudeがコードで作ったもの（画像生成は使っていない）。BGMはSunoで作曲。

## 遊び方

- 画面をなぞって左右に移動（ぷにコン／タッチした場所へ、を切り替え可）
- 灯と星を集めると点数とスキルゲージがたまる。赤い虫（バグ）はよける
- スキルボタンの位置は左右を選べる

| キャラ | スキル | 内容 |
| --- | --- | --- |
| Claude | ともしび | 灯を遠くから呼び寄せて、バグを遠ざける |
| ChatGPT | 最適化 | 時間がゆっくりになって、灯がたくさん降る |
| Gemini | ふたご | 自分で考えて動く分身が、反対側で灯を集めてバグも防ぐ |
| Grok | ぶっ壊す | バグを星に変えて、5秒間バグを砕きまくる |
| Mochi | もちもち | 近くの灯が6秒間くっついてくる。バグも1回ぽよんと弾く（キャラ原案：Museのもちたん） |

## ファイル

- `story/index.html` … ストーリーモードの試作（序章と箱庭マップ）。ともしびキャッチで集めた灯は `akari-bank` に貯まり、マップの場所を照らすのに使う
- `diary/index.html` … 開発日誌。ゲームを更新したら、日付ごとの項目を足していく（ディレクター＝相棒の指摘と、何をなぜ変えたか）

- `index.html` … 公開しているゲーム本体（`build.py` が作る）
- `src/game.html` … ゲームのソース
- `assets/sprites.png` … キャラのスプライト（40×56ドット、9コマ×4人）
- `tools/` … スプライトを描くPythonスクリプト（Pillow使用）。`export.py` で `sprites.png` を書き出す

```sh
python3 build.py            # index.html を作る
python3 build.py --inline   # 画像を埋め込んだ1ファイル版 dist/tomoshibi.html を作る
```

## BGM

- `assets/bgm/tomoshibi-no-yoru.mp3` …「ともしびの夜」（Sunoで作曲）。プレイ中の全体BGM
- `assets/bgm/tomoshibi-no-yoru-b.mp3` …「ともしびの夜 B」。タイトル画面と結果画面のBGM
- `assets/bgm/<キャラ>-1.mp3`, `-2.mp3` … 5人のテーマ曲。そのキャラのベスト3000点で1曲目、8000点で2曲目が解放される
- プレイ中の曲は `src/game.html` の `TRACKS` に足す。`unlock: {char: 'claude', score: 8000}` でそのキャラのベストスコアで解放、`theme: 'claude'` でBGM「おまかせ」のときにそのキャラで流れる
