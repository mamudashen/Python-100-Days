import re # 正则表达式模块
from pathlib import Path
from openai import OpenAI
import os
from sentence_transformers import SentenceTransformer

base_dir = Path(__file__).resolve().parent
docs_dir = base_dir / "docs"
markd1 = (base_dir / "README.md").read_text(encoding="utf-8")
markd2 = (docs_dir / "storage_guide.md").read_text(encoding="utf-8")
markd3 = (docs_dir / "troubleshooting.md").read_text(encoding="utf-8")
markd4 = (docs_dir / "web_guide.md").read_text(encoding="utf-8")


mard_list = {
     "readme" : markd1,
     "storage_guide" : markd2,
     "troubleshooting" : markd3,
     "web_guide" : markd4
}

chunks = []

for resource , md in mard_list.items():
    for section in re.split(r"(?m)^##[ \t]+", md)[1:]:
         title, _, content = section.partition("\n")
         chunks.append(
              {
                   "resource" : resource.strip(),
                   "title" : title.strip(),
                   "content" : content.strip()
              }
         )
     
passages = [f"passage:{chunk["title"]} \n {chunk["content"]} come from {chunk["resource"]}" for chunk in chunks]
model = SentenceTransformer("intfloat/multilingual-e5-small")
document_vector = model.encode(passages,normalize_embeddings=True)


def retrieve(question):
        question = f"query:{question}" #把问题转换成小写
        question_vector = model.encode(question,normalize_embeddings=True)
        scores = document_vector @ question_vector
        index = scores.argsort()[::-1][:2]
        input_content = "\n\n".join(f"{passages[i]}" for i in index)
        
        client = OpenAI(
            api_key= os.environ["DEEPSEEK_API_KEY"],
            base_url="https://api.deepseek.com"
        )
        response = client.responses.create(
            input=input_content + f"query:{question}",
            instructions=(
                "只根据提供的小节回答，并说出来源。"
        "如果小节只能回答类似的问题，却无法回答用户实际问的内容，"
        "请明确说文档没有说明，不要补全步骤。"),
        model="deepseek-flash"
        )

        return response.output_text , input_content
if __name__ == "__main__":
        
    while True:
        question = input("想了解什么？").strip()
        if not question:
            break
        else:
            answer = retrieve(question)
            print(answer)
