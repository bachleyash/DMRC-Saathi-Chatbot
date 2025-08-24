import time
import psutil
import os
from transformers import AutoTokenizer, AutoModel
import torch
import matplotlib.pyplot as plt
import pandas as pd

class CapacityDemo:
    def __init__(self):
        self.models = {}
        self.tokenizers = {}
        self.results = {
            'model': [],
            'load_time': [],
            'memory_usage': [],
            'model_size': [],
            'inference_time': []
        }
    
    def load_models(self):
        """Load all three models and measure load time + memory"""
        model_names = {
            'BERT': 'bert-base-uncased',
            'RoBERTa': 'roberta-base', 
            'DistilBERT': 'distilbert-base-uncased'
        }
        
        for name, model_name in model_names.items():
            print(f"Loading {name}...")
            
            # Measure load time
            start_time = time.time()
            
            # Measure memory before loading
            process = psutil.Process(os.getpid())
            memory_before = process.memory_info().rss / 1024 / 1024  # MB
            
            # Load model and tokenizer
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModel.from_pretrained(model_name)
            
            # Measure memory after loading
            memory_after = process.memory_info().rss / 1024 / 1024  # MB
            memory_used = memory_after - memory_before
            
            load_time = time.time() - start_time
            
            # Store models
            self.models[name] = model
            self.tokenizers[name] = tokenizer
            
            # Get model size (approximate)
            model_size = sum(p.numel() for p in model.parameters()) / 1_000_000  # Million parameters
            
            # Store results
            self.results['model'].append(name)
            self.results['load_time'].append(load_time)
            self.results['memory_usage'].append(memory_used)
            self.results['model_size'].append(model_size)
            
            print(f"{name} loaded in {load_time:.2f}s, Memory: {memory_used:.1f}MB, Size: {model_size:.1f}M params")
    
    def test_inference_speed(self):
        """Test inference speed with DMRC sample queries"""
        
        # Sample DMRC queries
        dmrc_queries = [
            "Hello how are you today?",
            "I want to travel from Rajiv Chowk to Laxmi Nagar",
            "Is wheelchair facility available at Central Secretariat station?",
            "How to go from CP to Dwarka by metro?",
            "Good morning, I need help with metro route",
            "What amenities are available at Kashmere Gate?",
            "Hi there, can you help me?",
            "I want to go from Red Fort to India Gate",
            "Is lift available at Rajouri Garden station?",
            "How much time to travel from Noida to Gurgaon?"
        ]
        
        print("\n" + "="*50)
        print("INFERENCE SPEED TEST")
        print("="*50)
        
        for model_name in self.models:
            print(f"\nTesting {model_name}...")
            
            total_time = 0
            model = self.models[model_name]
            tokenizer = self.tokenizers[model_name]
            
            # Test on all queries
            for query in dmrc_queries:
                start_time = time.time()
                
                # Tokenize and get embeddings
                inputs = tokenizer(query, return_tensors='pt', padding=True, truncation=True)
                with torch.no_grad():
                    outputs = model(**inputs)
                
                query_time = time.time() - start_time
                total_time += query_time
            
            avg_time = total_time / len(dmrc_queries)
            queries_per_second = 1 / avg_time
            
            # Store inference time
            model_idx = self.results['model'].index(model_name)
            self.results['inference_time'].append(avg_time * 1000)  # Convert to milliseconds
            
            print(f"{model_name}: {avg_time*1000:.1f}ms per query, {queries_per_second:.1f} queries/sec")
    
    def create_comparison_charts(self):
        """Create visual comparison charts"""
        df = pd.DataFrame(self.results)
        
        # Create subplots
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
        fig.suptitle('DMRC Saathi - Model Capacity Comparison', fontsize=16, fontweight='bold')
        
        # 1. Load Time
        ax1.bar(df['model'], df['load_time'], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax1.set_title('Model Load Time')
        ax1.set_ylabel('Time (seconds)')
        ax1.grid(True, alpha=0.3)
        
        # 2. Memory Usage
        ax2.bar(df['model'], df['memory_usage'], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax2.set_title('Memory Usage')
        ax2.set_ylabel('Memory (MB)')
        ax2.grid(True, alpha=0.3)
        
        # 3. Model Size
        ax3.bar(df['model'], df['model_size'], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax3.set_title('Model Size')
        ax3.set_ylabel('Parameters (Millions)')
        ax3.grid(True, alpha=0.3)
        
        # 4. Inference Speed
        ax4.bar(df['model'], df['inference_time'], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        ax4.set_title('Average Inference Time')
        ax4.set_ylabel('Time (milliseconds)')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('dmrc_capacity_comparison.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def print_summary(self):
        """Print capacity summary for presentation"""
        df = pd.DataFrame(self.results)
        
        print("\n" + "="*60)
        print("DMRC SAATHI - CAPACITY DEMO SUMMARY")
        print("="*60)
        print(f"{'Model':<12} {'Load(s)':<8} {'Memory(MB)':<12} {'Size(M)':<10} {'Speed(ms)':<10}")
        print("-" * 60)
        
        for _, row in df.iterrows():
            print(f"{row['model']:<12} {row['load_time']:<8.1f} {row['memory_usage']:<12.1f} {row['model_size']:<10.1f} {row['inference_time']:<10.1f}")
        
        # Recommendations
        print("\n" + "="*60)
        print("RECOMMENDATIONS FOR DMRC SAATHI:")
        print("="*60)
        
        fastest_model = df.loc[df['inference_time'].idxmin(), 'model']
        smallest_model = df.loc[df['model_size'].idxmin(), 'model']
        least_memory = df.loc[df['memory_usage'].idxmin(), 'model']
        
        print(f"🚀 FASTEST: {fastest_model} - Best for real-time chat responses")
        print(f"💾 SMALLEST: {smallest_model} - Best for mobile/resource-limited deployment")
        print(f"🧠 LEAST MEMORY: {least_memory} - Best for memory-constrained servers")
        print(f"\n💡 RECOMMENDATION: Use {fastest_model} for DMRC Saathi chatbot for best user experience!")

def main():
    print("DMRC Saathi Chatbot - Capacity Demo")
    print("Testing BERT, RoBERTa, and DistilBERT models...\n")
    
    demo = CapacityDemo()
    
    # Run capacity tests
    demo.load_models()
    demo.test_inference_speed()
    demo.create_comparison_charts()
    demo.print_summary()

if __name__ == "__main__":
    main()