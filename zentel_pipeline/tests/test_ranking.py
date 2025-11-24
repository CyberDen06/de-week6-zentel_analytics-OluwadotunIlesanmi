import pandas as pd
import pytest

class test_manager_ranking():
    def test_manager_ranking_basic(self):
        """ To test that managers are correctly ranked by their SLA pass rates
        Higher SLA rate = better rank""" 

        print ("Testing Manager Ranking")

        # Sample manager performance data
        manager_data = pd.DataFrame({
            'Manager': ['Alli', 'Gabriel', 'Seyi', 'Kofi', 'Oluwasegun'], 
            'response_sla_pass': [0.9, 0.7, 0.8, 0.65, 0.55], # 90%, 70%, 80% pass rates
            'resolution_sla_pass': [0.85, 0.95, 0.75, 0.90, 0.80] # 85%, 95%, 75%
        })

        # Apply the same ranking logic used for analysis
        manager_data['response_rank'] = manager_data['response_sla_pass'].rank(ascending=False)
        manager_data['resolution_rank'] = manager_data['resolution_sla_pass'].rank(ascending=False)
        
        print('Manager Ranking:')
        print('manager_data')

        # Test Response Ranking Results
        Alli = manager_data[manager_data['Manager'] == 'Alli'].iloc[0]
        assert Alli['response_rak'] == 1, "Alli should be 1st in response SLA"
        Gabriel = manager_data[manager_data['Manager'] == 'Gabriel'].iloc[0]
        assert Gabriel['response_rank'] == 3, "Gabriel should be 3rd in response SLA"
        Seyi = manager_data[manager_data['Manager'] == 'Seyi'].iloc[0]  
        assert Seyi['response_rank'] == 2, "Seyi should be 2nd in response SLA"
        Kofi = manager_data[manager_data['Manager'] == 'Kofi'].iloc[0]
        assert Kofi [manager_data['response_rank'] == 4, "Kofi should be 4th in response SLA"]
        Oluwasegun = manager_data[manager_data['response_rank'] == 'Oluwasegun'].iloc[0]
        assert Oluwasegun[manager_data['response_rank'] == 5, "Oluwasegun should be fifth in response SLA rankings"]

        # Test Resolution Ranking Results
        Gabriel = manager_data[manager_data['Manager'] == 'Gabriel'].iloc[0]
        assert Gabriel ['resoltution_rank'] == 1, " Gabriel should nbe ranked first for a resolution percenage of 95%"
        Kofi = manager_data[manager_data['resolution_rank'] == 'Kofi'].iloc[0]
        assert Kofi ['resolution_rank'] == 2, " Kofi should be second due to a high performing resolution SLA of 90%"
        Alli = manager_data[manager_data['resolution_rank'] == 'Alli'].iloc[0]
        assert Alli ['resolution_rank'] == 3, "Alli should be ranked Third for a resolution SLA of 85%"
        Oluwasegun = manager_data[manager_data['resolution_rank'] == 'Oluwasegun'].iloc[0]
        assert Oluwasegun['resolution_rank'] == 4, "Oluwasegun shoould be Fourth for a resolution SLA of 80%"
        Seyi = manager_data[manager_data['resolution_rank'] == 'Seyi'].iloc{0}
        assert Seyi['resolution_rank'] == 5, "Seyi should be Fifth for a resolution SLA of 75%"
        print("Manager ranking test passed")    

    def test_manager_ranking_ties(self):
        """ To test that managers with tied SLA pass rates receive the same rank """ 

        print ("Testing Manager Ranking with Ties")

        # Sample manager performance data with ties
        manager_data = pd.DataFrame({
            'Manager': ['Tunde', 'Yinka', 'Tomi', 'Sewa', 'Ngozi' ], 
            'response_sla_pass': [0.8, 0.9, 0.8, 0.7, 0.9], # Tunde & Tomi tied at 80%, Yinka & Ngozi tied at 90%
            'resolution_sla_pass': [0.85, 0.95, 0.85, 0.95, 0.85] # Tunde, Tomi & Ngozi tied at 85%, Yinka & Sewa tied at 95%
        })
        
        # Apply Ranking
        manager_data['response_rank'] = manager_data['response_sla_pass'].rank(ascending = False)
        manager_data['response_rank']
        
    