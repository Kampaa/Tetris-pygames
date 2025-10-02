from grid import Grid
from BLOCKS import *
import random
import pygame
import copy

class Game:
    def __init__(self):
        self.grid = Grid()
        self.blocks = [Iblock(), Jblock(), Lblock(), Oblock(), Sblock(), Tblock(), Zblock()]
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()
        self.saved_block = None
        self.game_over = False
        self.score = 0
        self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")
        self.drop_sound = pygame.mixer.Sound("Sounds/drop.ogg")
        
        pygame.mixer.music.load("Sounds/OG.ogg")
        pygame.mixer.music.play(-1)
    
  
    def update_score(self, lines_cleared):
        if lines_cleared == 1:
            self.score += 100
        if lines_cleared == 2:
            self.score += 300
        if lines_cleared == 3:
            self.score += 500
        if lines_cleared == 4:
            self.score += 800
    
    def reset(self):
        self.grid.reset()
        self.blocks = [Iblock(), Jblock(), Lblock(), Oblock(), Sblock(), Tblock(), Zblock()]
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()
        self.saved_block = None
    
    def get_random_block(self): 
        block_class = random.choice([Iblock, Jblock, Lblock, Oblock, Sblock, Tblock, Zblock])
        return block_class()
    
 
    def clone_block(self, src_block, keep_rotation=True):
        """Return a fresh block of the same type as src_block."""
        cls = type(src_block)
        new_block = cls()
        new_block.rotation_state = src_block.rotation_state if keep_rotation else 0
        return new_block
 #NEED FIX WHEN SWAPPING AND WOULD GO OUT OF GRID TRY NEW POSITION
 #NEED FIX COPY POSITION IN SAVED /NEXT ESPECIALLY FOR IBLOCK
 
    def save_block(self):
        if self.saved_block is None:
            # first save: just store a copy for preview
            self.saved_block = self.clone_block(self.current_block)
            self.current_block = self.next_block
            self.next_block = self.get_random_block()
        else:
            # keep copies in case we need to undo
            old_current = self.current_block
            old_saved = self.saved_block

            # make new sidebar preview
            new_saved = self.clone_block(self.current_block)

            # bring saved block back into play
            incoming = self.clone_block(self.saved_block, keep_rotation=True)
            incoming.row_offset = self.current_block.row_offset
            incoming.column_offset = self.current_block.column_offset

            
            self.saved_block = new_saved
            self.current_block = incoming

            
            if not self.block_inside() or not self.block_fits():
                # undo swap
                self.current_block = old_current
                self.saved_block = old_saved



    def draw_saved_block(self, screen, offset_x, offset_y):
        """Draw saved block neatly in the sidebar."""
        if self.saved_block is None:
            return

        tiles = self.saved_block.cells[self.saved_block.rotation_state]
        min_row = min(t.row for t in tiles)
        min_col = min(t.column for t in tiles)

        for t in tiles:
            px = offset_x + (t.column - min_col) * self.saved_block.cell_size
            py = offset_y + (t.row - min_row) * self.saved_block.cell_size
            rect = pygame.Rect(px, py, self.saved_block.cell_size - 1, self.saved_block.cell_size - 1)
            pygame.draw.rect(screen, self.saved_block.colors[self.saved_block.id], rect)

    def draw(self, screen):
        self.grid.draw(screen)
        self.current_block.draw(screen, 251, 11)
        self.next_block.draw(screen, 630, 240)
        self.draw_saved_block(screen, 20, 240)  # fixed sidebar preview
    
    def move_left(self):
        self.current_block.move(0, -1)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, 1)

    def move_right(self):
        self.current_block.move(0, 1)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, -1)

    def move_down(self):
        self.current_block.move(1, 0)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(-1, 0)
            self.lock_block()
    
 
    def block_fits(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_empty(tile.row, tile.column) == False:
                return False
        return True
    
    def block_inside(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_inside(tile.row, tile.column) == False:
                return False
        return True

  
    def lock_block(self):
        tiles = self.current_block.get_cell_positions()
        for position in tiles:
            self.grid.grid[position.row][position.column] = self.current_block.id
        self.current_block = self.next_block
        self.next_block = self.get_random_block()
        rows_cleared = self.grid.clear_full_rows()
        if rows_cleared > 0:
            self.clear_sound.play()
            self.update_score(rows_cleared)
        if self.block_fits() == False:
            self.game_over = True

    def hard_drop(self):
        while True:
            self.current_block.move(1, 0)
            if not self.block_inside() or not self.block_fits():
                self.current_block.move(-1, 0)
                self.lock_block()
                break
            self.drop_sound.play()

    def rotate(self):
        self.current_block.rotate()
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.undo_rotation()
