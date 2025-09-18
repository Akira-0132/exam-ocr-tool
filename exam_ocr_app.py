from google import genai
from google.genai import types
from PIL import Image
import os
import sys
from tkinter import Tk, filedialog

def configure_api_key():
    """
    環境変数からAPIキーを読み込み、Geminiクライアントを初期化します。
    キーが見つからない場合はエラーメッセージを表示して終了します。
    """
    # セキュリティのため、APIキーは環境変数から読み込むように修正しました。
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("エラー: 環境変数 'GOOGLE_API_KEY' が設定されていません。")
        print("APIキーを設定してから再度実行してください。")
        sys.exit(1) # スクリプトを終了
    return genai.Client(api_key=api_key)

def transcribe_exam_paper(client, image_path):
    """
    指定された画像ファイルの試験問題を文字起こしします。

    Args:
        client: Geminiクライアント
        image_path (str): 試験問題の画像ファイルへのパス。

    Returns:
        str: 文字起こしされたテキスト。エラーが発生した場合はNone。
    """
    try:
        print(f"画像を読み込んでいます: {image_path}")
        # 画像ファイルをバイトデータとして読み込み
        with open(image_path, 'rb') as f:
            image_bytes = f.read()
    except FileNotFoundError:
        print(f"エラー: 画像ファイルが見つかりません: {image_path}")
        return None
    except Exception as e:
        print(f"画像の読み込み中にエラーが発生しました: {e}")
        return None

    # 試験問題の文字起こしに特化したプロンプト
    prompt = """
    あなたは、日本の中学校の定期試験を極めて正確に読み取るための高度なOCRプログラムです。
    画像に含まれるすべてのテキスト情報を、元のレイアウトや構造を可能な限り忠実に再現しながら文字起こししてください。

    以下の点に特に注意してください：
    1.  **問題番号:** 「問１」「大問２」「(3)」などの問題番号は、間違いなく正確に読み取ってください。
    2.  **縦書きと横書き:** 縦書きと横書きのテキストが混在している場合も、それぞれを正しく認識し、適切に表現してください。
    3.  **ルビ（ふりがな）:** 漢字の横に小さな文字で書かれているルビは、可能な限り括弧書きで再現してください。例: 東京(とうきょう)
    4.  **選択肢:** 「ア」「イ」「ウ」「エ」や「①」「②」「③」「④」などの選択肢記号も正確に転記してください。
    5.  **図や表の中の文字:** 図形や表の中に含まれる文字や数字もすべて読み取ってください。
    6.  **下線や空欄:** 下線部 ___ や空欄 (     ) も、その存在がわかるように表現してください。
    7.  **全体のレイアウト:** 問題文、選択肢、図、解答欄などの配置関係がわかるように、改行やスペースを適切に使用してください。
    """

    print("Geminiに文字起こしをリクエストしています...")
    try:
        # 新しいGemini APIの形式で画像とプロンプトを送信
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type='image/jpeg',
                ),
                prompt
            ]
        )
        print("文字起こしが完了しました。")
        return response.text
    except Exception as e:
        print(f"Gemini APIの呼び出し中にエラーが発生しました: {e}")
        return None

# --- メインの実行部分 ---
if __name__ == "__main__":
    # APIキーの設定とクライアント初期化
    client = configure_api_key()

    # --- ファイル選択ダイアログを開く処理 ---
    # Tkinterのルートウィンドウを作成し、画面には表示しない
    root = Tk()
    root.withdraw()

    print("読み込む試験問題の画像ファイルを選択してください...")
    # ファイル選択ダイアログを表示し、ユーザーに画像ファイルを選ばせる
    target_image_path = filedialog.askopenfilename(
        title="文字起こしする画像ファイルを選択",
        filetypes=[("画像ファイル", "*.jpg *.jpeg *.png *.bmp *.gif"), ("すべてのファイル", "*.*")]
    )

    # ファイルが選択されなかった場合（ダイアログがキャンセルされた場合）はプログラムを終了
    if not target_image_path:
        print("ファイルが選択されませんでした。プログラムを終了します。")
        sys.exit(0)
    # --- ファイル選択処理ここまで ---

    # 文字起こし処理を実行
    transcribed_text = transcribe_exam_paper(client, target_image_path)

    # 結果を出力
    if transcribed_text:
        print("\n--- 文字起こし結果 ---")
        print(transcribed_text)

        # 結果をファイルに保存することも可能
        output_filename = "transcribed_result.txt"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(transcribed_text)
        print(f"\n結果を {output_filename} に保存しました。")

