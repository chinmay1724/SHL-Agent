import json
from pathlib import Path


class CatalogService:

    def __init__(self):

        data_path = Path("data") / "shl_product_catalog.json"

        with open(data_path, "r", encoding="utf-8") as f:
            self.catalog = json.load(f)

    def search(self, query, top_k=10):

        query = query.lower()

        scored = []

        for item in self.catalog:

            score = 0

            searchable_text = " ".join([
                item.get("name", ""),
                item.get("description", ""),
                " ".join(item.get("keys", [])),
                " ".join(item.get("job_levels", []))
            ]).lower()

            for word in query.split():

                if word in searchable_text:
                    score += 1

            if score > 0:

                scored.append((score, item))

        scored.sort(reverse=True, key=lambda x: x[0])

        return [x[1] for x in scored[:top_k]]

    def compare(self, assessment1, assessment2):

        first = None
        second = None

        for item in self.catalog:

            if assessment1.lower() in item["name"].lower():
                first = item

            if assessment2.lower() in item["name"].lower():
                second = item

        return first, second

    def get_by_name(self, name):

        for item in self.catalog:

            if name.lower() in item["name"].lower():
                return item

        return None

    def all(self):

        return self.catalog