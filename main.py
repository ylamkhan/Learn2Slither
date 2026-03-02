import argparse
import time
from environment import Environment
from interpreter import Interpreter
from agent import QAgent
from display import GameDisplay

def main():
    parser = argparse.ArgumentParser(description="Learn2Slither AI")
    parser.add_argument('-sessions', type=int, default=1, help='Number of training sessions') #[cite: 62]
    parser.add_argument('-save', type=str, help='Path to save the model') #[cite: 167]
    parser.add_argument('-load', type=str, help='Path to load a model') #[cite: 170]
    parser.add_argument('-visual', choices=['on', 'off'], default='on', help='Toggle visual display') #[cite: 156]
    parser.add_argument('-dontlearn', action='store_true', help='Disable learning (exploitation only)') #[cite: 153]
    parser.add_argument('-step-by-step', action='store_true', help='Wait for user input between steps') #[cite: 64]
    args = parser.parse_args()

    env = Environment()
    agent = QAgent()
    
    if args.load:
        agent.load_model(args.load)
        print(f"Loaded trained model from {args.load}")

    display = GameDisplay() if args.visual == 'on' else None

    for session in range(args.sessions):
        board_state = env.reset()
        game_over = False
        duration = 0
        max_len = len(env.snake)

        while not game_over:
            # 1. Interpreter converts Board -> State
            state_key, up, down, left, right = Interpreter.extract_state(board_state)
            
            # Print terminal output if visual is on
            if args.visual == 'on':
                Interpreter.print_terminal_vision(up, down, left, right) #[cite: 126]

            # 2. Agent chooses action
            action = agent.choose_action(state_key, is_learning=not args.dontlearn)
            if args.visual == 'on': print(f"Action chosen: {action}\n") #[cite: 126]

            # 3. Environment executes action
            next_board, reward, game_over = env.step(action)
            
            # 4. Agent learns
            if not args.dontlearn:
                next_state_key, _, _, _, _ = Interpreter.extract_state(next_board)
                agent.learn(state_key, action, reward, next_state_key)

            board_state = next_board
            duration += 1
            max_len = max(max_len, len(env.snake))

            # Rendering
            if display:
                if not display.handle_events(): return
                display.draw(board_state)
                
                if args.step_by_step:
                    input("Press Enter to continue to next step...")
                else:
                    time.sleep(0.1) # Configuration speed #[cite: 64]

        # End of session
        agent.decay_epsilon()
        print(f"Game over, max length = {max_len}, max duration = {duration}") #[cite: 167]

    if args.save:
        agent.save_model(args.save)
        print(f"Save learning state in {args.save}") #[cite: 167]

if __name__ == "__main__":
    main()