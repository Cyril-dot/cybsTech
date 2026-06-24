import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Ellipse
import matplotlib.colors as mcolors

def create_gold_trophy():
    # Set up the figure
    fig, ax = plt.subplots(figsize=(8, 12))
    ax.set_xlim(-5, 5)
    ax.set_ylim(-1, 12)
    ax.axis('off')

    # Gold Color Gradients (Highlights and Shadows)
    def gold_gradient(y_start, y_end, steps=100):
        # A custom gold metallic gradient mapping
        colors = []
        for i in range(steps):
            t = i / steps
            # Base gold
            r, g, b = 1.0, 0.84, 0.0
            # Add highlights (white/yellow) and shadows (dark brown)
            # Simulate metallic reflections using sine waves
            highlight = 0.5 + 0.5 * np.sin(t * np.pi * 4) 
            r = min(1.0, r + 0.2 * highlight)
            g = min(1.0, g + 0.2 * highlight)
            b = max(0.0, b - 0.1 * (1 - highlight))
            colors.append((r, g, b))
        return colors

    # 1. The Base (Bottom tier)
    base_bottom = Polygon(
        [(-3.2, 0.5), (3.2, 0.5), (3.6, 1.0), (2.8, 1.3), (-2.8, 1.3), (-3.6, 1.0)],
        closed=True, fill=True, color='#B8860B', zorder=1
    )
    ax.add_patch(base_bottom)

    # 2. The Base (Tier 2 - Wider)
    base_tier2 = Polygon(
        [(-3.5, 1.0), (3.5, 1.0), (3.1, 1.6), (-3.1, 1.6)],
        closed=True, fill=True, color='#DAA520', zorder=2
    )
    ax.add_patch(base_tier2)

    # 3. The Base (Main Cylinder)
    # We build this using a polygon with a custom metallic gradient for effect
    x_cyl = np.linspace(-2.5, 2.5, 50)
    y_cyl_bot = np.full_like(x_cyl, 1.6)
    y_cyl_top = np.full_like(x_cyl, 3.5)
    
    # Manually create the cylinder with a shine
    # Left/Right are darker, Center is bright (simulate 3D cylinder)
    for i in range(len(x_cyl)-1):
        x_pair = [x_cyl[i], x_cyl[i+1], x_cyl[i+1], x_cyl[i]]
        y_pair = [1.6, 1.6, 3.5, 3.5]
        
        # Calculate color based on x position (0 in center, +/- at edges)
        intensity = 1.0 - (abs(x_cyl[i]) / 2.8)
        # Add gold coloring
        r = min(1.0, 0.9 + intensity * 0.5)
        g = min(1.0, 0.7 + intensity * 0.5)
        b = 0.1
        
        # Introduce a sharp highlight in the middle
        if -0.5 < x_cyl[i] < 0.5:
            r, g, b = 1.0, 1.0, 0.8 # White-gold highlight
            
        ax.add_patch(Polygon(list(zip(x_pair, y_pair)), closed=True, color=(r, g, b), zorder=3))

    # 4. Stem of the Trophy
    # A series of stacked ellipses and polygons for the decorative neck
    # Bottom neck bulge
    ellipse_bulge = Ellipse((0, 4.2), width=1.2, height=0.4, color='#B8860B', zorder=4)
    ax.add_patch(ellipse_bulge)
    
    # Thin stem
    stem = Polygon([(-0.2, 3.5), (0.2, 3.5), (0.3, 4.7), (-0.3, 4.7)], closed=True, color='#DAA520', zorder=4)
    ax.add_patch(stem)
    # Add shine to stem
    stem_shine = Polygon([(-0.05, 3.6), (0.05, 3.6), (0.1, 4.6), (-0.1, 4.6)], closed=True, color='white', alpha=0.3, zorder=5)
    ax.add_patch(stem_shine)
    
    # Top stem knob
    ellipse_top = Ellipse((0, 5.0), width=1.6, height=0.5, color='#FFD700', zorder=6)
    ax.add_patch(ellipse_top)

    # 5. The Main Cup (Bowl)
    # Create points for the bowl shape (like a smooth U)
    bowl_x = np.linspace(-2.8, 2.8, 100)
    bowl_y = 8.5 - 1.8 * (bowl_x / 2.8)**2  # Parabolic curve
    
    # Use a similar technique to color the bowl with metallic 3D shading
    for i in range(len(bowl_x)-1):
        x_pair = [bowl_x[i], bowl_x[i+1], bowl_x[i+1], bowl_x[i]]
        # Map the bottom of the bowl to y=5.5, top to y=8.5
        # For a realistic bowl, we need proper vertical edges. 
        # Let's create an inner and outer wall.
        pass

    # A simpler, effective way to draw the bowl using layered shapes (Polygon)
    # Outer bowl background
    bowl_outer = Polygon(
        [(-2.8, 8.5), (2.8, 8.5), (1.9, 6.5), (1.6, 5.6), (0.5, 5.2), (-0.5, 5.2), (-1.6, 5.6), (-1.9, 6.5)],
        closed=True, color='#B8860B', zorder=7
    )
    ax.add_patch(bowl_outer)

    # Front/Inner bowl with reflections
    # This uses a polygon with a metallic gradient calculated manually
    # We will just plot a highly detailed polygon coloring
    
    # Create the bowl front face
    x_vals = np.linspace(-2.4, 2.4, 50)
    # Curved bottom
    y_vals = 5.2 + 1.0 * (x_vals / 2.4)**2 + 0.5 * (x_vals / 2.4)**4
    y_top = np.full_like(x_vals, 8.5) # Top rim
    
    for i in range(len(x_vals)-1):
        # Create a quadrilateral for this sliver
        xs = [x_vals[i], x_vals[i+1], x_vals[i+1], x_vals[i]]
        ys = [y_vals[i], y_vals[i+1], y_top[i+1], y_top[i]]
        
        # Metallic coloring based on x position
        center_dist = abs(x_vals[i] / 2.4)
        # Dark edges, center shine
        intensity = 0.6 + 0.4 * np.cos(center_dist * np.pi)
        
        # Gold colors (RGB)
        r = 0.8 + 0.3 * intensity
        g = 0.6 + 0.4 * intensity 
        b = 0.0 + 0.1 * intensity
        
        # Add a strong specular highlight in the center
        if center_dist < 0.2:
            r, g, b = 1.0, 1.0, 0.9
            
        ax.add_patch(Polygon(list(zip(xs, ys)), closed=True, color=(r, g, b), zorder=8))

    # 6. The Handles
    # Handle Function: draws a 'C' shape using two semi-circles
    def draw_handle(side_multiplier):
        # x-coordinates for the handle path
        t = np.linspace(0, np.pi, 50)
        
        # Top attachment point
        x1 = side_multiplier * 2.8
        y1 = 8.3
        
        # Outer curve
        x_outer = x1 + side_multiplier * (1.5 + 0.5 * np.cos(t))
        y_outer = y1 - 1.5 * np.sin(t) - 0.5
        
        # Inner curve
        x_inner = x1 + side_multiplier * (0.8 + 0.5 * np.cos(t))
        y_inner = y1 - 1.5 * np.sin(t) - 0.2
        
        # Connect them to make a filled shape
        handle_x = np.concatenate([x_outer, x_inner[::-1]])
        handle_y = np.concatenate([y_outer, y_inner[::-1]])
        
        handle_poly = Polygon(list(zip(handle_x, handle_y)), closed=True, color='#B8860B', zorder=6)
        ax.add_patch(handle_poly)
        
        # Handle highlight
        handle_h_x = np.concatenate([x_outer - 0.1*side_multiplier, x_inner[::-1] - 0.1*side_multiplier])
        handle_h_y = handle_y
        # Only add a very subtle highlight
        
    draw_handle(-1) # Left handle
    draw_handle(1)  # Right handle

    # 7. Rim of the Bowl
    # Top ellipse
    rim = Ellipse((0, 8.5), width=5.8, height=0.8, color='#DAA520', zorder=10)
    ax.add_patch(rim)
    rim_inner = Ellipse((0, 8.45), width=5.4, height=0.5, color='#8B6508', zorder=11) # Dark inner
    ax.add_patch(rim_inner)
    # Rim highlight
    rim_highlight = Ellipse((0, 8.55), width=5.6, height=0.3, color='white', alpha=0.3, zorder=12)
    ax.add_patch(rim_highlight)

    # 8. Shadow on the ground
    shadow = Ellipse((0, 0), width=8, height=1.2, color='black', alpha=0.3, zorder=0)
    ax.add_patch(shadow)

    # Show the image
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    create_gold_trophy()