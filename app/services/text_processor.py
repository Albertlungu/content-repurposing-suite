"""
Text Processing Service for Content Repurposing Suite
Uses local NLP (spaCy, VADER) or fallback heuristics.
"""

import re
import random
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class TextProcessor:
    """Process text content for repurposing."""
    
    def __init__(self):
        self.nlp = None
        self.sentiment_analyzer = None
        self._init_nlp()
    
    def _init_nlp(self):
        """Initialize NLP models if available."""
        try:
            import spacy
            # Try to load small English model
            self.nlp = spacy.load("en_core_web_sm")
            logger.info("spaCy model loaded successfully")
        except Exception as e:
            logger.warning(f"Could not load spaCy model: {e}. Using fallback heuristics.")
            self.nlp = None
        
        try:
            from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
            self.sentiment_analyzer = SentimentIntensityAnalyzer()
            logger.info("VADER sentiment analyzer loaded")
        except Exception as e:
            logger.warning(f"Could not load VADER: {e}")
            self.sentiment_analyzer = None
    
    def analyze_text(self, text: str) -> Dict[str, Any]:
        """
        Analyze text content and extract key information.
        
        Returns:
            Dictionary with analysis results
        """
        if not text or not text.strip():
            return self._empty_analysis()
        
        # Basic stats
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        analysis = {
            "word_count": len(words),
            "sentence_count": len(sentences),
            "avg_words_per_sentence": len(words) / max(len(sentences), 1),
            "estimated_reading_time_minutes": round(len(words) / 200, 1),  # 200 wpm
        }
        
        # Try NLP analysis if available
        if self.nlp:
            nlp_analysis = self._analyze_with_spacy(text)
            analysis.update(nlp_analysis)
        else:
            # Fallback heuristic analysis
            analysis.update(self._analyze_with_heuristics(text))
        
        # Sentiment analysis if available
        if self.sentiment_analyzer:
            sentiment = self.sentiment_analyzer.polarity_scores(text)
            analysis["sentiment"] = {
                "compound": sentiment["compound"],
                "positive": sentiment["pos"],
                "neutral": sentiment["neu"],
                "negative": sentiment["neg"],
                "label": self._get_sentiment_label(sentiment["compound"])
            }
        
        # Extract potential quotes/highlights
        analysis["highlights"] = self._extract_highlights(text, sentences)
        
        # Platform suggestions
        analysis["platform_suggestions"] = self._suggest_platforms(analysis)
        
        return analysis
    
    def _analyze_with_spacy(self, text: str) -> Dict[str, Any]:
        """Analyze text using spaCy NLP."""
        doc = self.nlp(text)
        
        # Extract entities
        entities = []
        for ent in doc.ents:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "start": ent.start_char,
                "end": ent.end_char
            })
        
        # Extract nouns and verbs for topic detection
        nouns = [token.text for token in doc if token.pos_ == "NOUN"]
        verbs = [token.text for token in doc if token.pos_ == "VERB"]
        
        # Simple topic extraction (most common nouns)
        from collections import Counter
        common_nouns = Counter(nouns).most_common(5)
        
        return {
            "entities": entities,
            "topics": [noun for noun, _ in common_nouns],
            "unique_nouns": len(set(nouns)),
            "unique_verbs": len(set(verbs)),
        }
    
    def _analyze_with_heuristics(self, text: str) -> Dict[str, Any]:
        """Fallback analysis using simple heuristics."""
        # Extract potential "important" words (capitalized, longer words)
        words = text.split()
        important_words = [w for w in words if len(w) > 5 and w[0].isupper()]
        
        # Simple topic detection (most frequent words excluding stopwords)
        from collections import Counter
        stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by"}
        content_words = [w.lower() for w in words if w.lower() not in stopwords and len(w) > 3]
        common_words = Counter(content_words).most_common(5)
        
        return {
            "entities": [],
            "topics": [word for word, _ in common_words],
            "important_words": important_words[:10],
            "method": "heuristic"
        }
    
    def _extract_highlights(self, text: str, sentences: List[str]) -> List[str]:
        """Extract potential quotes or highlights from text."""
        highlights = []
        
        # Look for sentences that might be quotes
        quote_indicators = ['"', "'", "said", "explained", "noted", "according", ":"]
        
        for sentence in sentences:
            # Check if it looks like a quote
            is_potential_quote = (
                any(indicator in sentence.lower() for indicator in quote_indicators) or
                sentence.startswith(('"', "'")) or
                len(sentence.split()) > 8  # Substantive sentence
            )
            
            if is_potential_quote and len(sentence) < 200:  # Not too long
                highlights.append(sentence)
        
        # If no highlights found, use first/last sentences
        if not highlights and sentences:
            highlights.append(sentences[0])
            if len(sentences) > 1:
                highlights.append(sentences[-1])
        
        return highlights[:5]  # Limit to 5 highlights
    
    def _suggest_platforms(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Suggest which platforms to repurpose content for."""
        word_count = analysis.get("word_count", 0)
        highlights = analysis.get("highlights", [])
        
        suggestions = []
        
        # Twitter/X: Good for short, punchy highlights
        if highlights:
            suggestions.append({
                "platform": "twitter",
                "snippets": min(len(highlights), 5),
                "reason": f"{len(highlights)} quotable highlights found"
            })
        
        # LinkedIn: Professional content
        if word_count > 300:
            suggestions.append({
                "platform": "linkedin",
                "snippets": 2,
                "reason": "Substantive content suitable for professional audience"
            })
        
        # TikTok/Reels: If there are engaging statements
        sentiment = analysis.get("sentiment", {})
        compound = sentiment.get("compound", 0) if isinstance(sentiment, dict) else 0
        if abs(compound) > 0.5:  # Strong sentiment
            suggestions.append({
                "platform": "tiktok",
                "snippets": 3,
                "reason": "Emotionally engaging content"
            })
        
        # Instagram: Visual content suggestions
        entities = analysis.get("entities", [])
        if entities:
            suggestions.append({
                "platform": "instagram",
                "snippets": 2,
                "reason": f"{len(entities)} named entities for visual content"
            })
        
        # Default fallback
        if not suggestions:
            suggestions.append({
                "platform": "twitter",
                "snippets": 3,
                "reason": "General content suitable for short-form posts"
            })
        
        return suggestions
    
    def _get_sentiment_label(self, compound_score: float) -> str:
        """Convert compound sentiment score to label."""
        if compound_score >= 0.05:
            return "positive"
        elif compound_score <= -0.05:
            return "negative"
        else:
            return "neutral"
    
    def _empty_analysis(self) -> Dict[str, Any]:
        """Return empty analysis structure."""
        return {
            "word_count": 0,
            "sentence_count": 0,
            "avg_words_per_sentence": 0,
            "estimated_reading_time_minutes": 0,
            "entities": [],
            "topics": [],
            "sentiment": {
                "compound": 0,
                "positive": 0,
                "neutral": 1,
                "negative": 0,
                "label": "neutral"
            },
            "highlights": [],
            "platform_suggestions": [
                {"platform": "twitter", "snippets": 1, "reason": "No content to analyze"}
            ]
        }
    
    def generate_snippet(self, text: str, platform: str, style: str = "default") -> Dict[str, Any]:
        """
        Generate a platform-specific snippet from text.
        
        Args:
            text: Source text
            platform: Target platform (twitter, linkedin, tiktok, instagram)
            style: Snippet style (default, question, list, quote)
        
        Returns:
            Dictionary with snippet text and metadata
        """
        analysis = self.analyze_text(text)
        highlights = analysis.get("highlights", [])
        
        if not highlights:
            highlights = [text[:100] + "..." if len(text) > 100 else text]
        
        # Platform-specific formatting
        if platform == "twitter":
            snippet = self._format_twitter(highlights, style)
        elif platform == "linkedin":
            snippet = self._format_linkedin(highlights, style)
        elif platform == "tiktok":
            snippet = self._format_tiktok(highlights, style)
        elif platform == "instagram":
            snippet = self._format_instagram(highlights, style)
        else:
            snippet = self._format_generic(highlights, style)
        
        return {
            "platform": platform,
            "style": style,
            "snippet": snippet,
            "character_count": len(snippet),
            "estimated_engagement": random.uniform(0.5, 0.9),  # Mock engagement score
            "hashtag_suggestions": self._generate_hashtags(analysis.get("topics", []))
        }
    
    def _format_twitter(self, highlights: List[str], style: str) -> str:
        """Format for Twitter/X."""
        highlight = highlights[0] if highlights else "Check this out!"
        
        if style == "question":
            return f"Did you know? {highlight}"
        elif style == "quote":
            return f'"{highlight}"'
        elif style == "list":
            return f"Key insight: {highlight}"
        else:
            # Default: truncate to ~240 chars
            if len(highlight) > 240:
                return highlight[:237] + "..."
            return highlight
    
    def _format_linkedin(self, highlights: List[str], style: str) -> str:
        """Format for LinkedIn."""
        highlight = highlights[0] if highlights else "Valuable insight"
        
        if style == "question":
            return f"What are your thoughts on this? {highlight}"
        elif style == "list":
            items = "\n• ".join(highlights[:3])
            return f"Key takeaways:\n• {items}"
        else:
            return f"Insightful perspective: {highlight}"
    
    def _format_tiktok(self, highlights: List[str], style: str) -> str:
        """Format for TikTok/Reels (caption style)."""
        highlight = highlights[0] if highlights else "You won't believe this!"
        
        if style == "question":
            return f"Agree or disagree? 👇 {highlight}"
        elif style == "challenge":
            return f"Challenge: {highlight} #challenge"
        else:
            return f"Wait until you hear this... {highlight} 🤯"
    
    def _format_instagram(self, highlights: List[str], style: str) -> str:
        """Format for Instagram."""
        highlight = highlights[0] if highlights else "Beautiful insight"
        
        if style == "quote":
            return f'"{highlight}" ✨'
        elif style == "tip":
            return f"Pro tip: {highlight} 💡"
        else:
            return f"{highlight} 🌟"
    
    def _format_generic(self, highlights: List[str], style: str) -> str:
        """Generic formatting."""
        return highlights[0] if highlights else "Content snippet"
    
    def _generate_hashtags(self, topics: List[str]) -> List[str]:
        """Generate relevant hashtags from topics."""
        hashtags = []
        for topic in topics[:5]:  # Limit to 5 topics
            # Clean topic for hashtag
            clean_topic = re.sub(r'[^a-zA-Z0-9]', '', topic)
            if clean_topic and len(clean_topic) > 2:
                hashtags.append(f"#{clean_topic.lower()}")
        
        # Add some general hashtags
        general_tags = ["#content", "#marketing", "#socialmedia", "#digital"]
        hashtags.extend(general_tags[:3])
        
        return hashtags[:5]  # Limit total hashtags


# Singleton instance
text_processor = TextProcessor()