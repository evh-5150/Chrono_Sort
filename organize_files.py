import os
import datetime
import shutil
from pathlib import Path # pathlib をインポート

def organize_files_by_creation_date_pathlib(target_directory: str):
    """
    指定されたディレクトリ内のファイルを，その作成日 (YYYY-MM) ごとのフォルダに整理します．

    Args:
        target_directory (str): 整理したいファイルが含まれるフォルダのパス．
    """
    # 文字列のパスを Path オブジェクトに変換
    target_path = Path(target_directory).expanduser()
    script_path = Path(__file__).resolve() # スクリプト自身の絶対パスを取得

    print(f"'{target_path}' 内のファイルを整理します...")

    if not target_path.is_dir():
        print(f"エラー: 指定されたフォルダ '{target_path}' が見つかりません．")
        return

    # target_path.iterdir() は Path オブジェクトのジェネレータを返す
    for source_path in target_path.iterdir():
        # スクリプト自身とディレクトリはスキップ
        if source_path == script_path or not source_path.is_file():
            continue

        try:
            # Macでより正確な作成日時 (birthtime) を取得することを試みる
            try:
                creation_timestamp = source_path.stat().st_birthtime
            except AttributeError:
                # st_birthtime が取得できない環境の場合は、ctime をフォールバックとして使用
                creation_timestamp = source_path.stat().st_ctime

            creation_date = datetime.datetime.fromtimestamp(creation_timestamp)
            
            # フォルダ名を 'YYYY-MM' 形式で作成
            folder_name = creation_date.strftime("%Y-%m")
            
            # pathlib でパスを結合 (演算子 / が使える)
            destination_folder = target_path / folder_name
            
            # 移動先フォルダがなければ作成 (存在すれば何もしない)
            destination_folder.mkdir(exist_ok=True)
            
            destination_path = destination_folder / source_path.name
            
            if destination_path.exists():
                print(f"スキップ: '{source_path.name}' は移動先に既に存在します．")
                continue
            
            # shutil.moveはPathオブジェクトも扱える
            shutil.move(source_path, destination_path)
            print(f"移動: '{source_path.name}' -> '{folder_name}' フォルダ")

        except Exception as e:
            print(f"エラー: '{source_path.name}' の処理中に問題が発生しました - {e}")

    print("\n整理が完了しました．")

# --- メインの実行部分 ---
if __name__ == "__main__":
    target_folder_input = input("整理したいフォルダの絶対パスを入力してください: ")
    # expanduserは関数呼び出し時に移動
    organize_files_by_creation_date_pathlib(target_folder_input)
