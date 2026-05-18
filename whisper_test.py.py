# 语音识别测试代码 - 使用 OpenAI Whisper
import whisper

def main():
    # 加载轻量级模型，CPU可运行
    model = whisper.load_model("base")

    # 语音文件路径（剪映生成的音频）
    audio_file = "voice_clip.mp3"

    # 执行语音识别（指定中文）
    result = model.transcribe(audio_file, language="zh")

    # 输出识别结果
    print("=" * 50)
    print("语音识别完成")
    print("识别文本：")
    print(result["text"])
    print("=" * 50)

if __name__ == "__main__":
    main()