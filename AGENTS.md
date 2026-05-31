# AGENTS.md

**Purpose** – Design and prototype for postgres based knowledge information retrieval system using relational 
and graph based information in python with text based user input and LLM based query generation.
                                                                                            
## Language & typing                                                                        
- Python ≥ 3.12, fully typed (`# type: ignore` only when explicitly justified).             
                                                                                            
## Package policy                                                                           
- Do **not** run `pip`, `uv`, `conda`, or any installer.                                    
- If a feature appears to need an external package, add a short justification and wait      
for user confirmation before proceeding.                                                    
                                                                                            
## Spec‑driven development flow                                                             
1. **Spec** – User describes the desired behavior.                                          
2. **✅ Confirm** – Agent asks for explicit confirmation before code generation.            
3. **Docstring** – Every public function/class must include a complete docstring (Google/   
NumPy style).                                                                               
4. **Module docs** – Create a Markdown file `<module>.md` that documents the module’s API   
and design decisions.                                                                       
5. **Unit test** – Add a test in `tests/test_<module>.py` covering each public callable.    
                                                                                            
## Running the code                                                                         
```sh                                                                                       
python -m <package>                                                                         
                                                                                            
Testing                                                                                     
                                                                                            
- Full suite: python -m unittest discover -s tests                                          
- Single file: python -m unittest tests/test_<module>.py                                    
                                                                                            
Lint & type‑check                                                                           
                                                                                            
- Lint: python -m pylint .                                                             
- Types: python -m mypy .                                                                   
                                                                                            
Documentation                                                                               
                                                                                            
- After creating module docs, combine them manually if desired: cat *.md > DOCS.md.         
                                                                                            
Gotchas                                                                                     
                                                                                            
- External libs – Any import outside the standard library triggers a warning and a pause
  for user approval.                                                                        

- Missing type hints - Agent will flag untyped signatures before committing

