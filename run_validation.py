import json
import os
from agent.planner import create_research_plan
from agent.executor import execute_plan
from agent.synthesizer import synthesize_report
from evaluation.evaluator import evaluate_agent
from evaluation.challenges import CHALLENGES

def run_all_challenges():
    print("Starting ARA-1 Validation Suite...\n")
    
    results_log = []
    
    os.makedirs("outputs/validation", exist_ok=True)
    
    for challenge in CHALLENGES:
        print(f"--- Running Challenge {challenge['id']} ({challenge['difficulty']}) ---")
        query = challenge['query']
        print(f"Query: {query}")
        
        try:
            print("  -> Planning...")
            plan = create_research_plan(query)
            
            print("  -> Executing Tools...")
            exec_results = execute_plan(plan, query)
            
            print("  -> Synthesizing Report...")
            report = synthesize_report(query, plan, exec_results)
            
            print("  -> Evaluating Metrics...")
            metrics = evaluate_agent(exec_results, report)
            
            score = metrics.get("overall_quality_score", 0)
            print(f"  => Success! Overall Score: {score:.2f}")
            
            results_log.append({
                "challenge_id": challenge["id"],
                "difficulty": challenge["difficulty"],
                "overall_score": score,
                "metrics": metrics
            })
            
            # Save individual report
            with open(f"outputs/validation/report_challenge_{challenge['id']}.md", "w", encoding="utf-8") as f:
                f.write(report)
                
        except Exception as e:
            print(f"  => FAILED: {str(e)}")
            results_log.append({
                "challenge_id": challenge["id"],
                "difficulty": challenge["difficulty"],
                "error": str(e)
            })

    # Save summary
    with open("outputs/validation/validation_summary.json", "w") as f:
        json.dump(results_log, f, indent=4)
        
    print("\nValidation complete! Summary saved to outputs/validation/validation_summary.json")

if __name__ == "__main__":
    run_all_challenges()
