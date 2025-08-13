from json import loads

def point_formmatter(point:int)-> str:
    """
    毫秒转srt时间格式
    :param point: 毫秒
    """
    milliseconds:int = point % 1000
    seconds:int = point // 1000
    minutes:int = seconds // 60
    seconds = seconds % 60
    hours:int = minutes // 60
    minutes = minutes % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"

# 字幕数据结构
class Subtitle:
    def __init__(self, inpoint: int, outpoint: int,text: str):
        self.inpoint = inpoint
        self.outpoint = outpoint
        self.text = text

# 字幕提取器
class SubtitleExtractor:
    def __init__(self, subtitles: list[Subtitle]):
        self.subtitles = subtitles

    def extract(self, subtitle_path: str, srt_path: str) -> None:
        # 提取字幕文本
        with open(subtitle_path, "r",encoding='utf-8') as f:
            data = loads(f.read())
            arr = data["timelineWidget"]["timeline"]["captionTracks"][0]["captions"]
            for item in arr:
                self.subtitles.append(Subtitle(item["inPoint"], item["outPoint"], item["captionText"]))

        # 生成 SRT 文件
        with open(srt_path, "w", encoding='utf-8') as f:
            cnt: int = 1
            for subtitle in self.subtitles:
                f.write(f"{cnt}\n")
                f.write(f"{point_formmatter(subtitle.inpoint)} --> {point_formmatter(subtitle.outpoint)}\n")
                f.write(f"{subtitle.text}\n\n")
                cnt += 1

if __name__ == "__main__":
    subtitles = []
    extractor = SubtitleExtractor(subtitles)
    from sys import argv
    if len(argv) != 3:
        print("Usage: python main.py <input_json_file> <output_srt_file>")
        exit(1)
    extractor.extract(argv[1], argv[2])
    print("SRT file generated successfully.")