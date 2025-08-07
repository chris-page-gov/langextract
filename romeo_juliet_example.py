#!/usr/bin/env python3
"""Romeo and Juliet extraction example using LangExtract."""

import langextract as lx
import os
import sys

def run_romeo_juliet_example():
    """Run a Romeo and Juliet extraction example."""
    
    # Simple Romeo and Juliet text sample
    input_text = """ROMEO. But soft! What light through yonder window breaks? 
    It is the east, and Juliet is the sun.
    Arise, fair sun, and kill the envious moon,
    Who is already sick and pale with grief,
    That thou her maid art far more fair than she.
    
    JULIET. O Romeo, Romeo! Wherefore art thou Romeo?
    Deny thy father and refuse thy name,
    Or, if thou wilt not, be but sworn my love,
    And I'll no longer be a Capulet."""

    # Define the extraction prompt
    prompt = """Extract characters, emotions, and relationships from the given text.
    Provide meaningful attributes for every entity to add context and depth.
    Important: Use exact text from the input for extraction_text. Do not paraphrase.
    Extract entities in order of appearance with no overlapping text spans.
    Note: In play scripts, speaker names appear in ALL-CAPS followed by a period."""

    # Provide examples to guide the model
    examples = [
        lx.data.ExampleData(
            text="ROMEO. But soft! What light through yonder window breaks? It is the east, and Juliet is the sun.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="character",
                    extraction_text="ROMEO",
                    attributes={"emotional_state": "wonder"}
                ),
                lx.data.Extraction(
                    extraction_class="emotion",
                    extraction_text="But soft!",
                    attributes={"feeling": "gentle awe", "character": "Romeo"}
                ),
                lx.data.Extraction(
                    extraction_class="relationship",
                    extraction_text="Juliet is the sun",
                    attributes={"type": "metaphor", "character_1": "Romeo", "character_2": "Juliet"}
                ),
            ]
        )
    ]

    print("🎭 Running Romeo and Juliet extraction example...")
    print("-" * 60)
    print(f"Input text length: {len(input_text)} characters")
    print("-" * 60)

    try:
        # Determine which model to use based on environment
        if os.getenv("USE_OLLAMA", "false").lower() == "true":
            print("Using Ollama local model...")
            result = lx.extract(
                text_or_documents=input_text,
                prompt_description=prompt,
                examples=examples,
                language_model_type=lx.inference.OllamaLanguageModel,
                model_id=os.getenv("MODEL_ID", "gemma2:2b"),
                model_url=os.getenv("OLLAMA_HOST", "http://localhost:11434"),
                temperature=0.3,
                fence_output=False,
                use_schema_constraints=False,
            )
        else:
            print("Using Gemini cloud model...")
            # Check if API key is available
            if not os.getenv("GOOGLE_API_KEY"):
                print("❌ GOOGLE_API_KEY environment variable not set!")
                print("Please set your Gemini API key or use Ollama with USE_OLLAMA=true")
                return False
                
            result = lx.extract(
                text_or_documents=input_text,
                prompt_description=prompt,
                examples=examples,
                model_id="gemini-2.5-flash",
            )

        print(f"\n✅ Extraction completed! Found {len(result.extractions)} entities")
        print("=" * 60)

        # Display results
        for i, extraction in enumerate(result.extractions, 1):
            print(f"\n{i}. {extraction.extraction_class.upper()}")
            print(f"   Text: '{extraction.extraction_text}'")
            if extraction.attributes:
                print(f"   Attributes: {extraction.attributes}")

        # Save results to files
        print(f"\n💾 Saving results...")
        
        # Save to JSONL format
        lx.io.save_annotated_documents([result], output_name="romeo_juliet_extractions.jsonl", output_dir=".")
        print("   - Saved to: romeo_juliet_extractions.jsonl")

        # Generate visualization
        html_content = lx.visualize("romeo_juliet_extractions.jsonl")
        with open("romeo_juliet_visualization.html", "w") as f:
            f.write(html_content)
        print("   - Interactive visualization: romeo_juliet_visualization.html")

        print("\n🎉 Romeo and Juliet extraction completed successfully!")
        return True

    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        print(f"Error type: {type(e).__name__}")
        return False

if __name__ == "__main__":
    success = run_romeo_juliet_example()
    sys.exit(0 if success else 1)
