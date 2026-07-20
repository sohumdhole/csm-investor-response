import re
import pandas as pd
from typing import Dict, List, Tuple, Any
import logging

logger = logging.getLogger(__name__)

class SECFilingsAnalyzer:
    """
    Scans corporate disclosures (Form 10-Ks) for Customer Success Management 
    and customer retention vocabulary, extracts concordances, and calculates 
    dictionary classification metrics.
    """
    def __init__(self, dictionary_terms: List[str]):
        """
        Args:
            dictionary_terms: List of keywords/phrases to search for.
        """
        self.dictionary_terms = [t.lower().strip() for t in dictionary_terms]
        # Compile a single regex for efficiency
        # Match whole words or phrases, boundary checking
        patterns = [rf'\b{re.escape(term)}\b' for term in self.dictionary_terms]
        self.regex = re.compile('|'.join(patterns), re.IGNORECASE)

    def count_terms(self, text: str) -> Dict[str, int]:
        """
        Scans a text document and returns a frequency dictionary of all 
        configured customer success terms.
        """
        counts = {term: 0 for term in self.dictionary_terms}
        if not text:
            return counts
            
        # Clean text slightly
        text_clean = text.lower()
        
        for term in self.dictionary_terms:
            # Count exact matches
            matches = re.findall(rf'\b{re.escape(term)}\b', text_clean)
            counts[term] = len(matches)
            
        return counts

    def calculate_csm_intensity(self, text: str) -> float:
        """
        Calculates the intensity of CSM language in the document:
        CSM Intensity = (Total CSM Term Occurrences / Total Word Count) * 10,000
        (i.e., CSM terms per 10k words).
        """
        if not text:
            return 0.0
            
        counts = self.count_terms(text)
        total_occurrences = sum(counts.values())
        
        words = text.split()
        word_count = len(words)
        
        if word_count == 0:
            return 0.0
            
        return (total_occurrences / word_count) * 10000.0

    def extract_passages(self, text: str, context_words: int = 30) -> List[Dict[str, Any]]:
        """
        Extracts passages (concordances) containing search terms with a 
        surrounding word window to facilitate manual validation.
        """
        passages = []
        if not text:
            return passages
            
        words = text.split()
        word_count = len(words)
        
        for i, word in enumerate(words):
            # Check if this word starts a matching phrase
            # For simplicity, we search in local window
            for term in self.dictionary_terms:
                term_words = term.split()
                n_term_words = len(term_words)
                
                if i + n_term_words <= word_count:
                    window_phrase = ' '.join(words[i:i+n_term_words]).lower()
                    # Clean punctuation
                    window_phrase_clean = re.sub(r'[^\w\s]', '', window_phrase).strip()
                    
                    if window_phrase_clean == re.sub(r'[^\w\s]', '', term).strip():
                        # Match found! Extract context window
                        start_idx = max(0, i - context_words)
                        end_idx = min(word_count, i + n_term_words + context_words)
                        
                        context_text = ' '.join(words[start_idx:end_idx])
                        passages.append({
                            'matched_term': term,
                            'location_idx': i,
                            'passage': f"... {context_text} ..."
                        })
                        
        return passages

    @staticmethod
    def calculate_validation_metrics(y_true: List[int], y_pred: List[int]) -> Dict[str, float]:
        """
        Calculates validation scores (Precision, Recall, F1) comparing 
        automated dictionary classifications against a manually labeled sample.
        """
        y_true = np.array(y_true)
        y_pred = np.array(y_pred)
        
        # True Positives, False Positives, False Negatives, True Negatives
        tp = np.sum((y_true == 1) & (y_pred == 1))
        fp = np.sum((y_true == 0) & (y_pred == 1))
        fn = np.sum((y_true == 1) & (y_pred == 0))
        tn = np.sum((y_true == 0) & (y_pred == 0))
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        accuracy = (tp + tn) / len(y_true) if len(y_true) > 0 else 0.0
        
        return {
            'accuracy': float(accuracy),
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1),
            'true_positives': int(tp),
            'false_positives': int(fp),
            'false_negatives': int(fn),
            'true_negatives': int(tn)
        }
import numpy as np # Import numpy inside the file just to support array operations in metrics
