"""
🚗 Highway Emergency Detection System - Next Generation
Advanced VANET Security with Hybrid Trust Model & AI Detection

Research-Level Implementation with Production-Grade UI
"""

import numpy as np
import random
import time
import json
from datetime import datetime, timedelta
from collections import defaultdict, deque
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple, Optional, Set
import hashlib
import threading
import queue
import logging
from pathlib import Path

# Machine Learning
from sklearn.ensemble import RandomForestClassifier, IsolationForest, GradientBoostingClassifier
from sklearn.svm import OneClassSVM
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score, roc_auc_score

# Visualization
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx

# Web
from flask import Flask, render_template, jsonify, request, send_file
from flask_cors import CORS
import io
import base64

# Set seeds
np.random.seed(42)
random.seed(42)

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ==================== ENHANCED DATA STRUCTURES ====================

@dataclass
class Location:
    x: float
    y: float
    timestamp: float = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = time.time()
    
    def distance_to(self, other: 'Location') -> float:
        return np.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)
    
    def speed_to(self, other: 'Location') -> float:
        """Calculate speed between two locations"""
        distance = self.distance_to(other)
        time_diff = abs(self.timestamp - other.timestamp)
        return distance / max(time_diff, 0.001)

@dataclass
class EmergencyReport:
    report_id: str
    vehicle_id: str
    timestamp: float
    location: Location
    emergency_type: str
    severity: int
    description: str
    confidence: float = 1.0
    witnesses: List[str] = None
    is_malicious: bool = False
    
    def __post_init__(self):
        if self.witnesses is None:
            self.witnesses = []

@dataclass
class Vehicle:
    vehicle_id: str
    location: Location
    speed: float
    direction: float
    vehicle_type: str = "car"  # car, truck, emergency
    is_malicious: bool = False
    malicious_type: str = None
    threat_level: float = 0.0
    
@dataclass
class TrustScore:
    direct_trust: float
    indirect_trust: float
    situational_trust: float
    overall_trust: float
    confidence: float
    timestamp: float = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = time.time()

# ==================== ENHANCED CRYPTOGRAPHIC LAYER ====================

class AdvancedCryptoManager:
    """Enhanced cryptographic operations with blockchain simulation"""
    
    def __init__(self):
        self.vehicle_keys = {}
        self.blockchain = []
        self.merkle_trees = {}
        
    def generate_signature(self, vehicle_id: str, report: EmergencyReport) -> str:
        """Generate cryptographic signature"""
        data = f"{vehicle_id}{report.timestamp}{report.location.x}{report.location.y}{report.emergency_type}{report.severity}"
        return hashlib.sha256(data.encode()).hexdigest()
    
    def verify_signature(self, vehicle_id: str, report: EmergencyReport, signature: str) -> bool:
        """Verify signature integrity"""
        expected = self.generate_signature(vehicle_id, report)
        return expected == signature
    
    def add_to_blockchain(self, report: EmergencyReport, trust_score: float):
        """Add verified report to blockchain"""
        block = {
            'index': len(self.blockchain),
            'timestamp': time.time(),
            'report_id': report.report_id,
            'vehicle_id': report.vehicle_id,
            'trust_score': trust_score,
            'previous_hash': self.blockchain[-1]['hash'] if self.blockchain else '0',
        }
        block['hash'] = hashlib.sha256(json.dumps(block, sort_keys=True).encode()).hexdigest()
        self.blockchain.append(block)
        return block
    
    def get_vehicle_history(self, vehicle_id: str) -> List[Dict]:
        """Get vehicle's blockchain history"""
        return [block for block in self.blockchain if block.get('vehicle_id') == vehicle_id]

# ==================== ADVANCED TRUST MODEL ====================

class AdvancedTrustModel:
    """Next-gen multi-dimensional trust with advanced algorithms"""
    
    def __init__(self):
        self.trust_history = defaultdict(lambda: {
            'correct_reports': 0,
            'total_reports': 0,
            'false_positives': 0,
            'last_report_time': 0,
            'behavioral_score': 1.0,
            'recommendations': [],
            'trust_trajectory': []
        })
        self.trust_decay_rate = 0.95
        self.min_trust = 0.0
        self.max_trust = 1.0
        self.community_trust = defaultdict(float)
        
    def compute_direct_trust(self, vehicle_id: str) -> float:
        """Enhanced direct trust with trajectory analysis"""
        history = self.trust_history[vehicle_id]
        
        if history['total_reports'] == 0:
            return 0.5
        
        # Base accuracy
        accuracy = history['correct_reports'] / history['total_reports']
        
        # Time decay
        time_since = time.time() - history['last_report_time']
        days = time_since / 86400
        decay = self.trust_decay_rate ** days
        
        # Trajectory analysis
        trajectory_bonus = self._analyze_trust_trajectory(history)
        
        # Behavioral multiplier
        behavioral = history['behavioral_score']
        
        direct_trust = (accuracy * decay * behavioral) + trajectory_bonus
        return np.clip(direct_trust, self.min_trust, self.max_trust)
    
    def _analyze_trust_trajectory(self, history: Dict) -> float:
        """Analyze trust improvement/degradation trend"""
        trajectory = history.get('trust_trajectory', [])
        if len(trajectory) < 3:
            return 0.0
        
        recent = trajectory[-5:]
        trend = np.polyfit(range(len(recent)), recent, 1)[0]
        return max(-0.1, min(0.1, trend))  # Cap bonus/penalty
    
    def compute_indirect_trust(self, vehicle_id: str, nearby_vehicles: List[str]) -> float:
        """Enhanced indirect trust with weighted recommendations"""
        if not nearby_vehicles:
            return 0.5
        
        weighted_recommendations = []
        for neighbor_id in nearby_vehicles:
            if neighbor_id == vehicle_id:
                continue
            
            neighbor_trust = self.compute_direct_trust(neighbor_id)
            neighbor_history = self.trust_history[neighbor_id]
            
            # Weight by neighbor's experience
            weight = min(1.0, neighbor_history['total_reports'] / 10.0)
            weighted_recommendations.append(neighbor_trust * weight)
        
        if not weighted_recommendations:
            return 0.5
        
        return np.clip(np.mean(weighted_recommendations), self.min_trust, self.max_trust)
    
    def compute_situational_trust(self, vehicle: Vehicle, report: EmergencyReport,
                                  context: Dict) -> float:
        """Advanced situational trust with context awareness"""
        
        # Speed consistency
        speed_factor = 1.0
        if report.emergency_type == 'accident':
            if vehicle.speed > 100:
                speed_factor = 0.4
            elif vehicle.speed < 20:
                speed_factor = 1.2
        
        # Density factor
        density = context.get('traffic_density', 0.5)
        density_factor = 0.5 + (density * 0.5)
        
        # Weather and visibility
        weather = context.get('weather_factor', 1.0)
        
        # Time of day (accidents more likely at rush hour)
        hour = datetime.now().hour
        time_factor = 1.2 if (7 <= hour <= 9) or (17 <= hour <= 19) else 1.0
        
        # Severity consistency
        severity_factor = 1.0
        if report.severity > 4 and density < 0.2:
            severity_factor = 0.5
        
        # Witness correlation
        witness_factor = min(1.5, 1.0 + len(report.witnesses) * 0.1)
        
        situational = (speed_factor * density_factor * weather * 
                      time_factor * severity_factor * witness_factor)
        
        return np.clip(situational, self.min_trust, self.max_trust)
    
    def compute_hybrid_trust(self, vehicle: Vehicle, report: EmergencyReport,
                            nearby_vehicles: List[str], context: Dict) -> TrustScore:
        """Compute comprehensive hybrid trust score"""
        
        direct = self.compute_direct_trust(vehicle.vehicle_id)
        indirect = self.compute_indirect_trust(vehicle.vehicle_id, nearby_vehicles)
        situational = self.compute_situational_trust(vehicle, report, context)
        
        history = self.trust_history[vehicle.vehicle_id]
        
        # Dynamic weights
        if history['total_reports'] < 5:
            w_direct, w_indirect, w_situational = 0.2, 0.4, 0.4
        elif history['total_reports'] < 20:
            w_direct, w_indirect, w_situational = 0.4, 0.3, 0.3
        else:
            w_direct, w_indirect, w_situational = 0.5, 0.3, 0.2
        
        overall = (w_direct * direct + w_indirect * indirect + w_situational * situational)
        confidence = min(1.0, history['total_reports'] / 20.0)
        
        trust_score = TrustScore(
            direct_trust=direct,
            indirect_trust=indirect,
            situational_trust=situational,
            overall_trust=overall,
            confidence=confidence
        )
        
        # Update trajectory
        history['trust_trajectory'].append(overall)
        if len(history['trust_trajectory']) > 50:
            history['trust_trajectory'].pop(0)
        
        return trust_score
    
    def update_trust(self, vehicle_id: str, was_correct: bool):
        """Update trust with learning"""
        history = self.trust_history[vehicle_id]
        history['total_reports'] += 1
        
        if was_correct:
            history['correct_reports'] += 1
            history['behavioral_score'] = min(1.0, history['behavioral_score'] + 0.01)
        else:
            history['false_positives'] += 1
            history['behavioral_score'] = max(0.0, history['behavioral_score'] - 0.05)
        
        history['last_report_time'] = time.time()

# ==================== ADVANCED ML DETECTOR ====================

class AdvancedMLDetector:
    """Enhanced ML with deep learning and ensemble methods"""
    
    def __init__(self):
        self.rf_classifier = RandomForestClassifier(n_estimators=150, max_depth=10, random_state=42)
        self.gb_classifier = GradientBoostingClassifier(n_estimators=100, random_state=42)
        self.mlp_classifier = MLPClassifier(hidden_layers=(64, 32), max_iter=500, random_state=42)
        self.isolation_forest = IsolationForest(contamination=0.15, random_state=42)
        self.one_class_svm = OneClassSVM(nu=0.15, kernel='rbf', gamma='auto')
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_importance = None
        
    def extract_features(self, vehicle: Vehicle, report: EmergencyReport,
                        trust_score: TrustScore, behavioral_score: float,
                        context: Dict) -> np.array:
        """Extract enhanced 15-dimensional feature vector"""
        features = [
            trust_score.direct_trust,
            trust_score.indirect_trust,
            trust_score.situational_trust,
            trust_score.overall_trust,
            trust_score.confidence,
            behavioral_score,
            report.severity / 5.0,  # Normalized
            vehicle.speed / 150.0,  # Normalized
            report.location.x / 50.0,  # Normalized
            report.location.y / 0.2,  # Normalized
            len(report.witnesses) / 10.0,  # Normalized
            context.get('traffic_density', 0.5),
            context.get('weather_factor', 1.0),
            datetime.fromtimestamp(report.timestamp).hour / 24.0,  # Time of day
            hash(report.emergency_type) % 100 / 100.0
        ]
        return np.array(features)
    
    def train(self, X: np.array, y: np.array):
        """Train ensemble of ML models"""
        if len(X) < 20:
            return
        
        X_scaled = self.scaler.fit_transform(X)
        
        # Train supervised models
        self.rf_classifier.fit(X_scaled, y)
        self.gb_classifier.fit(X_scaled, y)
        self.mlp_classifier.fit(X_scaled, y)
        
        # Train unsupervised models on normal data
        normal_data = X_scaled[y == 0]
        if len(normal_data) > 10:
            self.isolation_forest.fit(normal_data)
            self.one_class_svm.fit(normal_data)
        
        # Feature importance
        self.feature_importance = self.rf_classifier.feature_importances_
        
        self.is_trained = True
        logger.info(f"Models trained on {len(X)} samples")
    
    def predict(self, features: np.array) -> Tuple[float, Dict[str, float]]:
        """Advanced ensemble prediction"""
        if not self.is_trained:
            return 0.5, {'ensemble': 0.5}
        
        features_scaled = self.scaler.transform(features.reshape(1, -1))
        
        # Get predictions from all models
        rf_prob = self.rf_classifier.predict_proba(features_scaled)[0][1]
        gb_prob = self.gb_classifier.predict_proba(features_scaled)[0][1]
        mlp_prob = self.mlp_classifier.predict_proba(features_scaled)[0][1]
        
        if_pred = self.isolation_forest.predict(features_scaled)[0]
        if_score = 0.0 if if_pred == 1 else 1.0
        
        svm_pred = self.one_class_svm.predict(features_scaled)[0]
        svm_score = 0.0 if svm_pred == 1 else 1.0
        
        # Weighted ensemble (supervised models get more weight)
        ensemble = (0.25 * rf_prob + 
                   0.25 * gb_prob + 
                   0.2 * mlp_prob +
                   0.15 * if_score + 
                   0.15 * svm_score)
        
        scores = {
            'rf': rf_prob,
            'gb': gb_prob,
            'mlp': mlp_prob,
            'iforest': if_score,
            'svm': svm_score,
            'ensemble': ensemble
        }
        
        return ensemble, scores

# ==================== BEHAVIORAL ANALYZER ====================

class EnhancedBehavioralAnalyzer:
    """Advanced behavioral pattern detection"""
    
    def __init__(self):
        self.report_history = defaultdict(list)
        self.location_history = defaultdict(deque)
        self.interaction_graph = nx.DiGraph()
        self.max_history = 100
        
    def analyze_temporal_pattern(self, vehicle_id: str, current_time: float) -> float:
        """Detect temporal anomalies"""
        reports = self.report_history[vehicle_id]
        
        if len(reports) < 2:
            return 1.0
        
        # Recent frequency check
        hour_ago = current_time - 3600
        recent = [r for r in reports if r > hour_ago]
        
        if len(recent) > 15:  # Too many
            return 0.2
        
        # Regularity detection (bot-like behavior)
        if len(reports) >= 5:
            intervals = np.diff(sorted(reports[-10:]))
            if len(intervals) > 3:
                cv = np.std(intervals) / (np.mean(intervals) + 0.001)  # Coefficient of variation
                if cv < 0.1:  # Too regular
                    return 0.3
        
        # Burst detection
        recent_5min = [r for r in reports if r > current_time - 300]
        if len(recent_5min) > 5:
            return 0.4
        
        return 1.0
    
    def analyze_spatial_pattern(self, vehicle_id: str, location: Location) -> float:
        """Detect spatial anomalies including teleportation"""
        locations = self.location_history[vehicle_id]
        
        if len(locations) < 2:
            locations.append((time.time(), location))
            return 1.0
        
        last_time, last_loc = locations[-1]
        
        # Calculate required speed
        distance = last_loc.distance_to(location)
        time_diff = time.time() - last_time
        
        if time_diff > 0:
            speed_kmh = (distance / time_diff) * 3600
            
            # Teleportation detection
            if speed_kmh > 200:  # Unrealistic speed
                return 0.1
            elif speed_kmh > 150:  # Very high speed
                return 0.5
        
        locations.append((time.time(), location))
        if len(locations) > self.max_history:
            locations.popleft()
        
        return 1.0
    
    def analyze_clustering(self, vehicle_id: str, location: Location,
                          all_reports: List[EmergencyReport]) -> float:
        """Detect geographic clustering attacks"""
        vehicle_reports = [r for r in all_reports if r.vehicle_id == vehicle_id]
        
        if len(vehicle_reports) < 3:
            return 1.0
        
        recent_locations = [r.location for r in vehicle_reports[-10:]]
        
        # Calculate centroid
        center_x = np.mean([loc.x for loc in recent_locations])
        center_y = np.mean([loc.y for loc in recent_locations])
        
        # Check dispersion
        distances = [np.sqrt((loc.x - center_x)**2 + (loc.y - center_y)**2) 
                    for loc in recent_locations]
        avg_distance = np.mean(distances)
        
        if avg_distance < 0.5:  # Too clustered
            return 0.4
        
        return 1.0
    
    def detect_collusion(self, vehicle_id: str, nearby_vehicles: List[str]) -> float:
        """Detect collusion patterns using graph analysis"""
        # Build interaction graph
        for neighbor in nearby_vehicles:
            if not self.interaction_graph.has_edge(vehicle_id, neighbor):
                self.interaction_graph.add_edge(vehicle_id, neighbor, weight=1)
            else:
                self.interaction_graph[vehicle_id][neighbor]['weight'] += 1
        
        # Check for suspicious cliques
        try:
            if len(nearby_vehicles) > 3:
                # High interaction with same group repeatedly
                subgraph = self.interaction_graph.subgraph([vehicle_id] + nearby_vehicles)
                density = nx.density(subgraph)
                
                if density > 0.7:  # Highly connected = potential collusion
                    return 0.5
        except:
            pass
        
        return 1.0
    
    def update_history(self, vehicle_id: str, report_time: float):
        """Update behavioral history"""
        self.report_history[vehicle_id].append(report_time)
        if len(self.report_history[vehicle_id]) > self.max_history:
            self.report_history[vehicle_id].pop(0)

# ==================== GAME THEORY & INCENTIVES ====================

class AdvancedIncentiveSystem:
    """Enhanced game-theoretic incentive mechanism"""
    
    def __init__(self):
        self.reputation_scores = defaultdict(lambda: 100.0)
        self.rewards = defaultdict(float)
        self.penalties = defaultdict(float)
        self.transaction_history = defaultdict(list)
        
    def calculate_reward(self, vehicle_id: str, trust_score: float, 
                        report_verified: bool, impact: float = 1.0) -> float:
        """Calculate dynamic reward based on impact"""
        base_reward = 15.0 * impact
        
        if report_verified:
            reward = base_reward * trust_score * (1 + self.reputation_scores[vehicle_id] / 200)
            self.rewards[vehicle_id] += reward
            self.reputation_scores[vehicle_id] += reward * 0.15
            
            self.transaction_history[vehicle_id].append({
                'type': 'reward',
                'amount': reward,
                'timestamp': time.time()
            })
            return reward
        else:
            penalty = base_reward * 0.6
            self.penalties[vehicle_id] += penalty
            self.reputation_scores[vehicle_id] = max(0, 
                self.reputation_scores[vehicle_id] - penalty * 0.3)
            
            self.transaction_history[vehicle_id].append({
                'type': 'penalty',
                'amount': -penalty,
                'timestamp': time.time()
            })
            return -penalty
    
    def get_priority_level(self, vehicle_id: str) -> int:
        """Get QoS priority (1=highest, 5=lowest)"""
        rep = self.reputation_scores[vehicle_id]
        
        if rep > 180: return 1
        elif rep > 140: return 2
        elif rep > 100: return 3
        elif rep > 60: return 4
        else: return 5
    
    def apply_severe_penalty(self, vehicle_id: str, severity: float = 1.0):
        """Apply severe penalty for malicious behavior"""
        penalty = 75 * severity
        self.reputation_scores[vehicle_id] = max(0, 
            self.reputation_scores[vehicle_id] - penalty)
        self.penalties[vehicle_id] += penalty

# ==================== HIGHWAY NETWORK ====================

class AdvancedHighwayNetwork:
    """Enhanced highway network simulation"""
    
    def __init__(self, num_vehicles: int = 150, malicious_ratio: float = 0.2):
        self.highway_length = 50.0
        self.highway_width = 0.2
        self.vehicles = []
        self.reports = []
        self.current_time = time.time()
        self.weather_conditions = "clear"
        self.visibility = 1.0
        
        # Create vehicles with diversity
        vehicle_types = ['car'] * 80 + ['truck'] * 15 + ['emergency'] * 5
        
        for i in range(num_vehicles):
            is_malicious = random.random() < malicious_ratio
            
            malicious_type = None
            if is_malicious:
                malicious_type = random.choice([
                    'on-off', 'fake-report', 'collusion', 'sybil', 'selective'
                ])
            
            v_type = random.choice(vehicle_types) if i < len(vehicle_types) else 'car'
            base_speed = 80 if v_type == 'car' else 60 if v_type == 'truck' else 100
            
            vehicle = Vehicle(
                vehicle_id=f"V{i:04d}",
                location=Location(
                    x=random.uniform(0, self.highway_length),
                    y=random.uniform(0, self.highway_width)
                ),
                speed=random.uniform(base_speed - 10, base_speed + 20),
                direction=random.uniform(0, 2 * np.pi),
                vehicle_type=v_type,
                is_malicious=is_malicious,
                malicious_type=malicious_type,
                threat_level=random.uniform(0.7, 1.0) if is_malicious else random.uniform(0.0, 0.2)
            )
            self.vehicles.append(vehicle)
        
        logger.info(f"Network created: {num_vehicles} vehicles ({int(num_vehicles * malicious_ratio)} malicious)")
    
    def update_vehicle_positions(self, time_delta: float = 1.0):
        """Update all vehicle positions"""
        for vehicle in self.vehicles:
            distance = (vehicle.speed / 3600.0) * time_delta
            
            vehicle.location.x += distance * np.cos(vehicle.direction)
            vehicle.location.y += distance * np.sin(vehicle.direction)
            
            # Wrap around
            vehicle.location.x = vehicle.location.x % self.highway_length
            vehicle.location.y = np.clip(vehicle.location.y, 0, self.highway_width)
            
            vehicle.location.timestamp = time.time()
            
            # Occasional direction change
            if random.random() < 0.05:
                vehicle.direction += random.uniform(-0.3, 0.3)
            
            # Speed variation
            if random.random() < 0.1:
                base = 80 if vehicle.vehicle_type == 'car' else 60
                vehicle.speed = np.clip(vehicle.speed + random.uniform(-5, 5), 
                                       base - 20, base + 30)
    
    def find_nearby_vehicles(self, location: Location, radius: float = 5.0) -> List[Vehicle]:
        """Find vehicles within radius"""
        return [v for v in self.vehicles if v.location.distance_to(location) <= radius]
    
    def get_context(self, location: Location) -> Dict:
        """Get environmental context"""
        nearby = self.find_nearby_vehicles(location, radius=2.0)
        density = len(nearby) / (np.pi * 4.0)  # vehicles per km²
        
        # Simulate weather effects
        weather_factor = 0.85 if self.weather_conditions == "rain" else 1.0
        
        return {
            'traffic_density': min(1.0, density / 10.0),
            'weather_factor': weather_factor,
            'visibility': self.visibility,
            'nearby_count': len(nearby)
        }

# ==================== MAIN DETECTION SYSTEM ====================

class NextGenDetectionSystem:
    """Advanced detection system with all components integrated"""
    
    def __init__(self, num_vehicles: int = 150, malicious_ratio: float = 0.2):
        self.network = AdvancedHighwayNetwork(num_vehicles, malicious_ratio)
        self.trust_model = AdvancedTrustModel()
        self.behavioral_analyzer = EnhancedBehavioralAnalyzer()
        self.ml_detector = AdvancedMLDetector()
        self.crypto_manager = AdvancedCryptoManager()
        self.incentive_system = AdvancedIncentiveSystem()
        
        self.verified_reports = []
        self.blocked_vehicles: Set[str] = set()
        self.quarantined_vehicles: Set[str] = set()
        
        self.stats = {
            'total_reports': 0,
            'malicious_detected': 0,
            'true_positives': 0,
            'true_negatives': 0,
            'false_positives': 0,
            'false_negatives': 0,
            'reports_per_type': defaultdict(int),
            'detections_per_attack': defaultdict(int)
        }
        
        self.training_data = {'features': [], 'labels': []}
        self.performance_log = []
        
    def generate_report(self, vehicle: Vehicle) -> Optional[EmergencyReport]:
        """Generate emergency report (honest or malicious)"""
        
        if vehicle.is_malicious:
            # Malicious behavior patterns
            if vehicle.malicious_type == 'fake-report':
                prob = 0.4
            elif vehicle.malicious_type == 'on-off':
                prob = 0.5 if random.random() < 0.5 else 0.05
            elif vehicle.malicious_type == 'selective':
                prob = 0.3 if datetime.now().hour in [8, 17] else 0.1
            else:
                prob = 0.25
            
            if random.random() < prob:
                emergency_type = random.choice(['accident', 'breakdown', 'hazard', 'congestion'])
                
                report = EmergencyReport(
                    report_id=f"R{int(time.time() * 1000)}_{vehicle.vehicle_id}",
                    vehicle_id=vehicle.vehicle_id,
                    timestamp=time.time(),
                    location=Location(vehicle.location.x, vehicle.location.y),
                    emergency_type=emergency_type,
                    severity=random.randint(3, 5),
                    description=f"Malicious {emergency_type} report",
                    confidence=random.uniform(0.7, 1.0),
                    is_malicious=True
                )
                return report
        else:
            # Honest reporting (rare)
            if random.random() < 0.06:
                emergency_type = random.choice(['accident', 'breakdown', 'hazard'])
                
                report = EmergencyReport(
                    report_id=f"R{int(time.time() * 1000)}_{vehicle.vehicle_id}",
                    vehicle_id=vehicle.vehicle_id,
                    timestamp=time.time(),
                    location=Location(vehicle.location.x, vehicle.location.y),
                    emergency_type=emergency_type,
                    severity=random.randint(1, 4),
                    description=f"Legitimate {emergency_type}",
                    confidence=random.uniform(0.8, 1.0),
                    is_malicious=False
                )
                
                # Add witnesses for real emergencies
                nearby = self.network.find_nearby_vehicles(report.location, 3.0)
                report.witnesses = [v.vehicle_id for v in nearby[:min(3, len(nearby))]]
                
                return report
        
        return None
    
    def verify_report(self, vehicle: Vehicle, report: EmergencyReport) -> Tuple[bool, float, Dict]:
        """Comprehensive report verification"""
        
        # 1. Crypto verification
        signature = self.crypto_manager.generate_signature(vehicle.vehicle_id, report)
        if not self.crypto_manager.verify_signature(vehicle.vehicle_id, report, signature):
            return False, 1.0, {'reason': 'crypto_failed'}
        
        # 2. Get context
        context = self.network.get_context(report.location)
        nearby_vehicles = self.network.find_nearby_vehicles(report.location, 5.0)
        nearby_ids = [v.vehicle_id for v in nearby_vehicles]
        
        # 3. Trust computation
        trust_score = self.trust_model.compute_hybrid_trust(
            vehicle, report, nearby_ids, context
        )
        
        # 4. Behavioral analysis
        temporal = self.behavioral_analyzer.analyze_temporal_pattern(
            vehicle.vehicle_id, report.timestamp
        )
        spatial = self.behavioral_analyzer.analyze_spatial_pattern(
            vehicle.vehicle_id, report.location
        )
        clustering = self.behavioral_analyzer.analyze_clustering(
            vehicle.vehicle_id, report.location, self.network.reports
        )
        collusion = self.behavioral_analyzer.detect_collusion(
            vehicle.vehicle_id, nearby_ids
        )
        
        behavioral_score = (temporal + spatial + clustering + collusion) / 4.0
        
        # 5. ML prediction
        features = self.ml_detector.extract_features(
            vehicle, report, trust_score, behavioral_score, context
        )
        ml_malicious_prob, ml_scores = self.ml_detector.predict(features)
        
        # Collect training data
        self.training_data['features'].append(features)
        self.training_data['labels'].append(1 if report.is_malicious else 0)
        
        # Retrain periodically
        if len(self.training_data['features']) % 75 == 0 and len(self.training_data['features']) > 50:
            X = np.array(self.training_data['features'])
            y = np.array(self.training_data['labels'])
            self.ml_detector.train(X, y)
        
        # 6. Ensemble decision with adaptive thresholds
        trust_weight = 0.35
        behavioral_weight = 0.30
        ml_weight = 0.35
        
        # Adjust based on confidence
        if trust_score.confidence < 0.3:
            ml_weight = 0.5
            trust_weight = 0.2
        
        legitimacy_score = (
            trust_weight * trust_score.overall_trust +
            behavioral_weight * behavioral_score +
            ml_weight * (1 - ml_malicious_prob)
        )
        
        is_legitimate = legitimacy_score > 0.5
        confidence = abs(legitimacy_score - 0.5) * 2  # Scale to 0-1
        
        details = {
            'trust': asdict(trust_score),
            'behavioral': {
                'temporal': temporal,
                'spatial': spatial,
                'clustering': clustering,
                'collusion': collusion,
                'overall': behavioral_score
            },
            'ml': ml_scores,
            'ml_malicious_prob': ml_malicious_prob,
            'legitimacy_score': legitimacy_score,
            'context': context
        }
        
        return is_legitimate, confidence, details
    
    def process_report(self, vehicle: Vehicle, report: EmergencyReport):
        """Process and verify report"""
        
        self.stats['total_reports'] += 1
        self.stats['reports_per_type'][report.emergency_type] += 1
        
        is_legitimate, confidence, details = self.verify_report(vehicle, report)
        
        # Ground truth comparison
        actual_legitimate = not report.is_malicious
        
        # Update stats
        if is_legitimate and actual_legitimate:
            self.stats['true_negatives'] += 1
            self.trust_model.update_trust(vehicle.vehicle_id, True)
            self.incentive_system.calculate_reward(vehicle.vehicle_id, confidence, True)
        elif is_legitimate and not actual_legitimate:
            self.stats['false_negatives'] += 1
            self.trust_model.update_trust(vehicle.vehicle_id, False)
        elif not is_legitimate and actual_legitimate:
            self.stats['false_positives'] += 1
            self.trust_model.update_trust(vehicle.vehicle_id, False)
        elif not is_legitimate and not actual_legitimate:
            self.stats['true_positives'] += 1
            self.stats['malicious_detected'] += 1
            
            if vehicle.malicious_type:
                self.stats['detections_per_attack'][vehicle.malicious_type] += 1
            
            self.incentive_system.apply_severe_penalty(vehicle.vehicle_id, vehicle.threat_level)
            
            # Progressive punishment
            history = self.trust_model.trust_history[vehicle.vehicle_id]
            if history['false_positives'] > 3:
                self.quarantined_vehicles.add(vehicle.vehicle_id)
            if history['false_positives'] > 7:
                self.blocked_vehicles.add(vehicle.vehicle_id)
        
        # Blockchain logging
        if is_legitimate or not actual_legitimate:
            self.crypto_manager.add_to_blockchain(report, details['legitimacy_score'])
        
        # Update behavioral history
        self.behavioral_analyzer.update_history(vehicle.vehicle_id, report.timestamp)
        
        # Store verified reports
        if is_legitimate:
            self.verified_reports.append({
                'report': asdict(report),
                'vehicle': asdict(vehicle),
                'confidence': confidence,
                'details': details,
                'timestamp': time.time()
            })
        
        self.network.reports.append(report)
        
        # Log performance
        if self.stats['total_reports'] % 100 == 0:
            self._log_performance()
        
        return {
            'is_legitimate': is_legitimate,
            'confidence': confidence,
            'details': details
        }
    
    def _log_performance(self):
        """Log performance metrics"""
        total = self.stats['total_reports']
        if total == 0:
            return
        
        accuracy = (self.stats['true_positives'] + self.stats['true_negatives']) / total
        
        self.performance_log.append({
            'timestamp': time.time(),
            'total_reports': total,
            'accuracy': accuracy,
            'blocked_count': len(self.blocked_vehicles)
        })
    
    def get_dashboard_data(self) -> Dict:
        """Get comprehensive data for dashboard"""
        total = self.stats['total_reports']
        
        metrics = {'accuracy': 0, 'precision': 0, 'recall': 0, 'f1': 0}
        
        if total > 0:
            tp = self.stats['true_positives']
            tn = self.stats['true_negatives']
            fp = self.stats['false_positives']
            fn = self.stats['false_negatives']
            
            metrics['accuracy'] = (tp + tn) / total
            metrics['precision'] = tp / (tp + fp) if (tp + fp) > 0 else 0
            metrics['recall'] = tp / (tp + fn) if (tp + fn) > 0 else 0
            
            if metrics['precision'] + metrics['recall'] > 0:
                metrics['f1'] = 2 * (metrics['precision'] * metrics['recall']) / (metrics['precision'] + metrics['recall'])
        
        # Top/bottom trust scores
        trust_rankings = []
        for vehicle in self.network.vehicles[:50]:
            trust = self.trust_model.compute_direct_trust(vehicle.vehicle_id)
            trust_rankings.append({
                'vehicle_id': vehicle.vehicle_id,
                'trust': trust,
                'is_malicious': vehicle.is_malicious,
                'malicious_type': vehicle.malicious_type,
                'reputation': self.incentive_system.reputation_scores[vehicle.vehicle_id],
                'threat_level': vehicle.threat_level
            })
        
        return {
            'stats': {
                **self.stats,
                **metrics,
                'blocked': len(self.blocked_vehicles),
                'quarantined': len(self.quarantined_vehicles),
                'blockchain_size': len(self.crypto_manager.blockchain)
            },
            'vehicles': [{
                'id': v.vehicle_id,
                'x': v.location.x,
                'y': v.location.y,
                'speed': v.speed,
                'type': v.vehicle_type,
                'is_malicious': v.is_malicious,
                'malicious_type': v.malicious_type,
                'threat_level': v.threat_level,
                'blocked': v.vehicle_id in self.blocked_vehicles,
                'quarantined': v.vehicle_id in self.quarantined_vehicles
            } for v in self.network.vehicles],
            'recent_reports': self.verified_reports[-30:],
            'trust_rankings': sorted(trust_rankings, key=lambda x: x['trust'], reverse=True),
            'performance_log': self.performance_log[-20:],
            'attack_distribution': dict(self.stats['detections_per_attack']),
            'report_distribution': dict(self.stats['reports_per_type'])
        }
    
    def run_simulation(self, duration: int = 120):
        """Run enhanced simulation"""
        logger.info(f"Starting simulation for {duration} seconds...")
        start = time.time()
        iteration = 0
        
        while time.time() - start < duration:
            iteration += 1
            
            self.network.update_vehicle_positions(1.0)
            
            for vehicle in self.network.vehicles:
                if vehicle.vehicle_id in self.blocked_vehicles:
                    continue
                
                report = self.generate_report(vehicle)
                if report:
                    self.process_report(vehicle, report)
            
            if iteration % 10 == 0:
                self._print_progress()
            
            time.sleep(0.5)  # Faster updates
        
        logger.info("Simulation complete!")
        self._print_final_stats()
    
    def _print_progress(self):
        """Print progress"""
        total = self.stats['total_reports']
        if total > 0:
            acc = (self.stats['true_positives'] + self.stats['true_negatives']) / total
            print(f"\r📊 Reports: {total} | Detected: {self.stats['malicious_detected']} | "
                  f"Acc: {acc:.1%} | Blocked: {len(self.blocked_vehicles)}", end='', flush=True)
    
    def _print_final_stats(self):
        """Print final statistics"""
        print(f"\n\n{'='*70}")
        print("FINAL RESULTS")
        print('='*70)
        
        total = self.stats['total_reports']
        if total > 0:
            tp, tn, fp, fn = (self.stats['true_positives'], self.stats['true_negatives'],
                             self.stats['false_positives'], self.stats['false_negatives'])
            
            acc = (tp + tn) / total
            prec = tp / (tp + fp) if (tp + fp) > 0 else 0
            rec = tp / (tp + fn) if (tp + fn) > 0 else 0
            f1 = 2 * (prec * rec) / (prec + rec) if (prec + rec) > 0 else 0
            
            print(f"Total Reports: {total}")
            print(f"Malicious Detected: {self.stats['malicious_detected']}")
            print(f"\nAccuracy: {acc:.2%}")
            print(f"Precision: {prec:.2%}")
            print(f"Recall: {rec:.2%}")
            print(f"F1 Score: {f1:.2%}")
            print(f"\nBlocked: {len(self.blocked_vehicles)}")
            print(f"Quarantined: {len(self.quarantined_vehicles)}")
            print('='*70 + '\n')

# ==================== WEB INTERFACE ====================

app = Flask(__name__)
CORS(app)

system = None
simulation_thread = None

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/data')
def get_data():
    if system:
        return jsonify(system.get_dashboard_data())
    return jsonify({'error': 'Not initialized'})

@app.route('/api/start', methods=['POST'])
def start_sim():
    global system, simulation_thread
    
    params = request.json or {}
    system = NextGenDetectionSystem(
        num_vehicles=params.get('num_vehicles', 150),
        malicious_ratio=params.get('malicious_ratio', 0.2)
    )
    
    def run():
        system.run_simulation(duration=600)
    
    simulation_thread = threading.Thread(target=run, daemon=True)
    simulation_thread.start()
    
    return jsonify({'status': 'started'})

def main():
    """Entry point"""
    import os
    os.makedirs('templates', exist_ok=True)
    
    # Will create awesome dashboard HTML next
    print("Starting Next-Gen Highway Detection System...")
    app.run(host='0.0.0.0', port=3000, debug=False)

if __name__ == '__main__':
    main()
