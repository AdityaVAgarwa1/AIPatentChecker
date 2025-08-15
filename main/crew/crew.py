from crewai import Crew, Process, Task
from agent.agents import product_analyst_agent, similarity_search_agent, comparison_analyst_agent, legal_search_tool
from langchain.prompts import PromptTemplate

class ProductSimilarityCrew:
    def run(self, product_description):
        # Skip the crew entirely and do direct database search with analysis
        try:
            print(f"Searching database directly for: {product_description}")
            
            # Search database with the full product description
            main_search_result = legal_search_tool.search(product_description)
            
            # Extract key terms for additional searches
            key_terms = self._extract_key_terms(product_description)
            print(f"Extracted key terms: {key_terms}")
            
            # Search for each key term
            detailed_results = []
            for term in key_terms:
                try:
                    result = legal_search_tool.search(term)
                    if result and len(result.strip()) > 10:
                        detailed_results.append(f"**Search Term: {term}**\n{result}\n")
                except Exception as e:
                    detailed_results.append(f"**Search Term: {term}**\nError: {str(e)}\n")
            
            # Use a single agent to analyze the real database results
            analysis_task = Task(
                description=f"""Analyze the following REAL database search results for the product: "{product_description}"

                Main Search Results:
                {main_search_result}
                
                Detailed Search Results:
                {''.join(detailed_results)}
                
                Your task:
                1. Analyze what was actually found in the database
                2. Identify if there are similar products/patents in the database
                3. List specific similarities and differences
                4. Provide a clear conclusion: "MATCHES FOUND" or "NO MATCHES"
                5. Make recommendations based on actual findings
                
                CRITICAL: Base your analysis ONLY on the actual database results provided above. Do not invent or imagine any products.""",
                agent=comparison_analyst_agent,
                expected_output="A detailed analysis based solely on the actual database search results provided."
            )
            
            # Execute single task
            crew = Crew(
                agents=[comparison_analyst_agent],
                tasks=[analysis_task],
                process=Process.sequential,
                verbose=True
            )
            
            analysis_result = crew.kickoff()
            
            # Combine everything into final output
            final_output = f"""
# Product Similarity Analysis Report

## Your Product Description
{product_description}

## Database Search Results
### Main Search
{main_search_result}

### Detailed Term Searches
{''.join(detailed_results)}

## AI Analysis of Database Results
{str(analysis_result)}

## Summary
This analysis is based on actual searches of your ChromaDB patent database. The results above show what was actually found in your database for the product you described.
"""
            
            return final_output
            
        except Exception as e:
            return f"""
# Product Similarity Analysis Report

## Your Product Description
{product_description}

## Error
❌ Database search failed: {str(e)}

## Recommendation
Please check your database connection and try again.
"""
    
    def _extract_key_terms(self, product_description):
        """Extract key searchable terms from product description"""
        # Simple keyword extraction
        words = product_description.lower().split()
        
        # Filter out common words and keep technical terms
        stop_words = {'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'new', 'that', 'this'}
        key_terms = []
        
        for word in words:
            word = word.strip('.,!?()[]{}":;')
            if len(word) > 3 and word not in stop_words:
                key_terms.append(word)
        
        # Return most relevant terms (limit to 3-5)
        return key_terms[:5]

if __name__ == "__main__":
    crew = ProductSimilarityCrew()
    product_desc = "A new smartphone with a dual-camera system, a curved OLED display, and a gesture-based user interface."
    result = crew.run(product_description=product_desc)
    print("\n\n###################")
    print("## Product Similarity Analysis ##")
    print("###################")
    print(result)
