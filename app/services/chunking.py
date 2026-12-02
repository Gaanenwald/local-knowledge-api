class Chunker:
    def __init__(self, tokenizer, chunk_size: int = 500, chunk_overlap: int = 50):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be greater than 0")
        if chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative")
        if chunk_size <= chunk_overlap:
            raise ValueError("chunk_overlap must be less than chunk_size")

        self.tokenizer = tokenizer
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk(self, blocks: list[dict]) -> list[dict]:
        result = []
        chunk = {
            "content": [],
            "token_count": 0,
            "heading_path": []
        }
        has_content = False

        for block in blocks:
            content = block["content"]
            heading_path = block["heading_path"]
            token_count = self.tokenizer.count_tokens(content)

            if has_content and (
                    chunk["token_count"] + token_count > self.chunk_size
                    or chunk["heading_path"] != heading_path
            ):
                chunk["content"] = "\n\n".join(chunk["content"])
                result.append(chunk)

                chunk = {
                    "content": [],
                    "token_count": 0,
                    "heading_path": []
                }

            chunk["content"].append(content)
            chunk["token_count"] += token_count
            chunk["heading_path"] = heading_path.copy()
            has_content = True

        if has_content:
            chunk["content"] = "\n\n".join(chunk["content"])
            result.append(chunk)

        return result
