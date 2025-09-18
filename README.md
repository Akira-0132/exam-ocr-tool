# 定期試験文字起こしツール

定期試験の画像を自動で文字起こしするPythonアプリケーションです。Google Gemini AIを使用して、試験問題を高精度でテキスト化します。

## 機能

- 画像ファイルから試験問題を自動文字起こし
- 問題番号、選択肢、図表内の文字も正確に認識
- 縦書き・横書き混在テキストに対応
- ルビ（ふりがな）の認識
- 結果をテキストファイルに保存

## 必要な環境

- Python 3.7以上
- Google Gemini APIキー

## インストール

1. リポジトリをクローン：
```bash
git clone https://github.com/あなたのユーザー名/定期試験文字起こしツール.git
cd 定期試験文字起こしツール
```

2. 必要なパッケージをインストール：
```bash
pip install -r requirements.txt
```

3. Google AI StudioでAPIキーを取得：
   - https://aistudio.google.com/ にアクセス
   - Googleアカウントでログイン
   - 「Get API key」でAPIキーを生成

4. 環境変数を設定：
```powershell
# PowerShellの場合
$env:GOOGLE_API_KEY = "あなたのAPIキー"

# または恒久的に設定
setx GOOGLE_API_KEY "あなたのAPIキー"
```

## 使い方

1. プログラムを実行：
```bash
python exam_ocr_app.py
```

2. ファイル選択ダイアログで画像ファイルを選択

3. 文字起こし結果が表示され、`transcribed_result.txt`に保存されます

## 対応画像形式

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)

## 注意事項

- APIキーは他人に教えないでください
- 大きな画像ファイルは処理に時間がかかる場合があります
- インターネット接続が必要です

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
