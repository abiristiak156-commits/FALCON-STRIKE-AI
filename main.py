"""
Project: FALCON-STRIKE AI | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.bvr_loyal_wingman import AirCombatTactics
from modules.hypersonic_sim import StrategicAirAnalytics

if __name__ == "__main__":
    tactics = AirCombatTactics()
    strat = StrategicAirAnalytics()
    print(tactics.compute_bvr_solution(72.0, 3.5))
    print(tactics.coordinate_loyal_wingman(3))
    print(tactics.deploy_phantom_decoys(8))
    print(strat.predict_hypersonic_impact(6.2, 45, 320))
    print(strat.evaluate_ai_dogfight_maneuver(8.1, 145))
