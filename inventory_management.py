"""
Sistema di Gestione Inventario Semplice
Ideale per piccole aziende, negozi, magazzini
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class InventoryManager:
    def __init__(self, filename: str = "inventario.json"):
        self.filename = filename
        self.inventory = self.load_inventory()
    
    def load_inventory(self) -> Dict:
        """Carica l'inventario dal file JSON"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return {}
        return {}
    
    def save_inventory(self):
        """Salva l'inventario nel file JSON"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.inventory, f, indent=2, ensure_ascii=False)
    
    def add_product(self, code: str, name: str, quantity: int, price: float, category: str = "Generale"):
        """Aggiunge un nuovo prodotto all'inventario"""
        self.inventory[code] = {
            "nome": name,
            "quantita": quantity,
            "prezzo": price,
            "categoria": category,
            "data_aggiornamento": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.save_inventory()
        print(f"✅ Prodotto '{name}' aggiunto con successo!")
    
    def update_quantity(self, code: str, new_quantity: int):
        """Aggiorna la quantità di un prodotto"""
        if code in self.inventory:
            old_qty = self.inventory[code]["quantita"]
            self.inventory[code]["quantita"] = new_quantity
            self.inventory[code]["data_aggiornamento"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.save_inventory()
            print(f"✅ Quantità aggiornata: {old_qty} → {new_quantity}")
        else:
            print(f"❌ Prodotto con codice '{code}' non trovato!")
    
    def remove_product(self, code: str):
        """Rimuove un prodotto dall'inventario"""
        if code in self.inventory:
            name = self.inventory[code]["nome"]
            del self.inventory[code]
            self.save_inventory()
            print(f"✅ Prodotto '{name}' rimosso dall'inventario!")
        else:
            print(f"❌ Prodotto con codice '{code}' non trovato!")
    
    def search_product(self, search_term: str) -> List[Dict]:
        """Cerca prodotti per nome o codice"""
        results = []
        search_term = search_term.lower()
        
        for code, product in self.inventory.items():
            if (search_term in code.lower() or 
                search_term in product["nome"].lower() or
                search_term in product["categoria"].lower()):
                results.append({"codice": code, **product})
        
        return results
    
    def low_stock_alert(self, threshold: int = 5) -> List[Dict]:
        """Trova prodotti con scorte basse"""
        low_stock = []
        for code, product in self.inventory.items():
            if product["quantita"] <= threshold:
                low_stock.append({"codice": code, **product})
        return low_stock
    
    def get_total_value(self) -> float:
        """Calcola il valore totale dell'inventario"""
        total = sum(product["quantita"] * product["prezzo"] 
                   for product in self.inventory.values())
        return total
    
    def display_inventory(self):
        """Mostra tutto l'inventario in formato tabellare"""
        if not self.inventory:
            print("📦 Inventario vuoto!")
            return
        
        print(f"\n{'='*80}")
        print(f"{'CODICE':<10} {'NOME':<25} {'QTÀ':<8} {'PREZZO':<10} {'CATEGORIA':<15}")
        print(f"{'='*80}")
        
        for code, product in self.inventory.items():
            print(f"{code:<10} {product['nome']:<25} {product['quantita']:<8} "
                  f"€{product['prezzo']:<9.2f} {product['categoria']:<15}")
        
        print(f"{'='*80}")
        print(f"Valore totale inventario: €{self.get_total_value():.2f}")
        print(f"Totale prodotti: {len(self.inventory)}")

def main():
    """Funzione principale con menu interattivo"""
    inventory = InventoryManager()
    
    while True:
        print(f"\n{'='*50}")
        print("🏪 SISTEMA GESTIONE INVENTARIO")
        print(f"{'='*50}")
        print("1. Visualizza inventario")
        print("2. Aggiungi prodotto")
        print("3. Aggiorna quantità")
        print("4. Rimuovi prodotto")
        print("5. Cerca prodotti")
        print("6. Alert scorte basse")
        print("7. Statistiche inventario")
        print("0. Esci")
        print(f"{'='*50}")
        
        try:
            choice = input("Scegli un'opzione (0-7): ").strip()
            
            if choice == "0":
                print(" Arrivederci!")
                break
            
            elif choice == "1":
                inventory.display_inventory()
            
            elif choice == "2":
                print("\n➕ AGGIUNGI NUOVO PRODOTTO")
                code = input("Codice prodotto: ").strip().upper()
                if code in inventory.inventory:
                    print(" Codice già esistente!")
                    continue
                
                name = input("Nome prodotto: ").strip()
                quantity = int(input("Quantità: "))
                price = float(input("Prezzo unitario (€): "))
                category = input("Categoria (opzionale): ").strip() or "Generale"
                
                inventory.add_product(code, name, quantity, price, category)
            
            elif choice == "3":
                print("\n AGGIORNA QUANTITÀ")
                code = input("Codice prodotto: ").strip().upper()
                new_qty = int(input("Nuova quantità: "))
                inventory.update_quantity(code, new_qty)
            
            elif choice == "4":
                print("\n🗑️ RIMUOVI PRODOTTO")
                code = input("Codice prodotto da rimuovere: ").strip().upper()
                confirm = input(f"Sei sicuro di voler rimuovere '{code}'? (s/n): ").lower()
                if confirm == 's':
                    inventory.remove_product(code)
            
            elif choice == "5":
                print("\n🔍 CERCA PRODOTTI")
                search_term = input("Termine di ricerca (nome/codice/categoria): ").strip()
                results = inventory.search_product(search_term)
                
                if results:
                    print(f"\n Trovati {len(results)} risultati:")
                    for product in results:
                        print(f"• {product['codice']} - {product['nome']} "
                              f"(Qtà: {product['quantita']}, €{product['prezzo']:.2f})")
                else:
                    print(" Nessun prodotto trovato!")
            
            elif choice == "6":
                print("\n ALERT SCORTE BASSE")
                threshold = int(input("Soglia minima (default 5): ") or "5")
                low_stock = inventory.low_stock_alert(threshold)
                
                if low_stock:
                    print(f" {len(low_stock)} prodotti con scorte basse:")
                    for product in low_stock:
                        print(f"• {product['codice']} - {product['nome']} "
                              f"(Rimanenti: {product['quantita']})")
                else:
                    print(" Tutte le scorte sono sufficienti!")
            
            elif choice == "7":
                print("\n STATISTICHE INVENTARIO")
                total_products = len(inventory.inventory)
                total_value = inventory.get_total_value()
                total_items = sum(p["quantita"] for p in inventory.inventory.values())
                
                print(f"• Prodotti diversi: {total_products}")
                print(f"• Articoli totali: {total_items}")
                print(f"• Valore inventario: €{total_value:.2f}")
                
                if total_products > 0:
                    avg_value = total_value / total_products
                    print(f"• Valore medio per prodotto: €{avg_value:.2f}")
            
            else:
                print(" Opzione non valida!")
        
        except ValueError:
            print(" Inserisci un valore numerico valido!")
        except KeyboardInterrupt:
            print("\n Uscita forzata. Arrivederci!")
            break
        except Exception as e:
            print(f" Errore: {e}")

if __name__ == "__main__":
    main()