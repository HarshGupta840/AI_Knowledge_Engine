
from statistics import mean

from langchain_text_splitters import RecursiveCharacterTextSplitter
from enterprise_knowledge.ingestion.loader import load_all_documents


EXPERIMENTS = [
    {"name": "A - Current baseline", "chunk_size": 500, "chunk_overlap": 100},
    {"name": "B - Small chunks", "chunk_size": 256, "chunk_overlap": 30},
    {"name": "C - Medium chunks", "chunk_size": 512, "chunk_overlap": 50},
    {"name": "D - Medium with more overlap", "chunk_size": 512, "chunk_overlap": 100},
    {"name": "E - Large chunks", "chunk_size": 768, "chunk_overlap": 100},
    {"name": "F - Very large chunks", "chunk_size": 1024, "chunk_overlap": 150},
]

SEPARATORS = ["\n\n", "\n", " ", ""]


def create_splitter(experiment):

    return RecursiveCharacterTextSplitter(
        chunk_size=experiment["chunk_size"],
        chunk_overlap=experiment["chunk_overlap"],
        separators=SEPARATORS,
    )


def evaluate_chunking(documents, experiment):

    splitter = create_splitter(experiment)

    all_chunks = []

    for document in documents:
        chunks = splitter.split_text(document.content)
        all_chunks.extend(chunks)

    chunk_lengths = [len(chunk) for chunk in all_chunks]

    return {
        "name": experiment["name"],
        "chunk_size": experiment["chunk_size"],
        "overlap": experiment["chunk_overlap"],
        "total_chunks": len(all_chunks),
        "average_length": round(mean(chunk_lengths), 2),
        "minimum_length": min(chunk_lengths),
        "maximum_length": max(chunk_lengths),
    }


def inspect_chunks(document):

    print("\n" + "=" * 100)
    print("DOCUMENT:", document.metadata.get("title"))
    print("DOCUMENT ID:", document.document_id)
    print("=" * 100)

    # Inspect three representative configurations
    selected_experiments = [
        EXPERIMENTS[1],  # Small
        EXPERIMENTS[0],  # Baseline
        EXPERIMENTS[5],  # Very large
    ]

    for experiment in selected_experiments:

        splitter = create_splitter(experiment)
        chunks = splitter.split_text(document.content)
        inspect_overlap(chunks)

        print("\n" + "#" * 100)
        print(
            f"{experiment['name']} | "
            f"Size: {experiment['chunk_size']} | "
            f"Overlap: {experiment['chunk_overlap']} | "
            f"Total chunks: {len(chunks)}"
        )
        print("#" * 100)

        # Print first three chunks
        for index, chunk in enumerate(chunks, start=1):

            print(f"\nCHUNK {index}")
            print("-" * 80)
            print("Length:", len(chunk))
            print(chunk)
            print("-" * 80)


def main():

    documents = load_all_documents()

    print(f"\nTotal documents loaded: {len(documents)}")

    # Part 1: Chunk statistics
    print("\n" + "=" * 100)
    print("CHUNKING EXPERIMENT RESULTS")
    print("=" * 100)

    results = []

    for experiment in EXPERIMENTS:
        result = evaluate_chunking(documents, experiment)
        results.append(result)

    print(
        f"\n{'Experiment':<32}"
        f"{'Size':<10}"
        f"{'Overlap':<10}"
        f"{'Chunks':<12}"
        f"{'Avg Length':<14}"
        f"{'Min':<8}"
        f"{'Max':<8}"
    )

    print("-" * 100)

    for result in results:
        print(
            f"{result['name']:<32}"
            f"{result['chunk_size']:<10}"
            f"{result['overlap']:<10}"
            f"{result['total_chunks']:<12}"
            f"{result['average_length']:<14}"
            f"{result['minimum_length']:<8}"
            f"{result['maximum_length']:<8}"
        )

    # Part 2: Actual chunk inspection
    target_document = next(
        (
            document for document in documents
            if "Payment Service" in document.metadata.get("title", "")
        ),
        None,
    )

    if target_document is None:
        raise ValueError("Payment Service document not found.")

    inspect_chunks(target_document)



def inspect_overlap(chunks):

    print("\nOVERLAP ANALYSIS")
    print("=" * 80)

    for index in range(len(chunks) - 1):

        current_chunk = chunks[index]
        next_chunk = chunks[index + 1]

        max_possible = min(len(current_chunk), len(next_chunk))

        overlap_length = 0

        for size in range(max_possible, 0, -1):

            if current_chunk[-size:] == next_chunk[:size]:
                overlap_length = size
                break

        print(f"\nBetween Chunk {index + 1} and Chunk {index + 2}")
        print("Actual overlap:", overlap_length, "characters")

        if overlap_length:
            print("Repeated text:", repr(current_chunk[-overlap_length:]))
        else:
            print("No exact textual overlap detected.")

if __name__ == "__main__":
    main()
