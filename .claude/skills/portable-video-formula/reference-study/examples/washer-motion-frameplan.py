#!/usr/bin/env python3
"""Generate an original 6-second, 30-fps motion PLAN CSV; does not render video.
Units are metres and seconds. All numbers are illustrative, not extracted from the references.
"""
from pathlib import Path
import argparse, csv, math

FPS=30
FRAMES=180
G=9.81
RADIUS=0.035
THICKNESS=0.004
F_RELEASE=8
Z_GROUND_CENTER=THICKNESS/2
DROP_HEIGHT=0.5
Z_START=Z_GROUND_CENTER+DROP_HEIGHT
RESTITUTION=0.22
T_IMPACT=math.sqrt(2*DROP_HEIGHT/G)
V_PRE=G*T_IMPACT
V_BOUNCE=RESTITUTION*V_PRE
T_BOUNCE=2*V_BOUNCE/G

def smoothstep(u):
    u=max(0.0,min(1.0,u))
    return 3*u*u-2*u*u*u

def pos_and_velocity(frame):
    if frame < F_RELEASE:
        return Z_START,0.0,'held'
    tau=(frame-F_RELEASE)/FPS
    if tau < T_IMPACT:
        return Z_START-0.5*G*tau*tau,-G*tau,'fall'
    rebound=tau-T_IMPACT
    if rebound < T_BOUNCE:
        return Z_GROUND_CENTER+V_BOUNCE*rebound-0.5*G*rebound*rebound,V_BOUNCE-G*rebound,'first bounce'
    return Z_GROUND_CENTER,0.0,'rest (second impact clamped)'

parser=argparse.ArgumentParser()
parser.add_argument('--output', default=str(Path(__file__).with_name('washer-motion-frameplan.csv')))
parser.add_argument('--force', action='store_true', help='allow overwriting the output')
args=parser.parse_args()
out=Path(args.output)
out.parent.mkdir(parents=True, exist_ok=True)
if out.exists() and not args.force:
    raise SystemExit(f'Output exists: {out}. Choose --output or pass --force.')
with out.open('w',newline='',encoding='utf8') as f:
    w=csv.writer(f)
    w.writerow(['frame_0based','time_s','washer_center_z_m','washer_vertical_velocity_m_per_s','washer_state','camera_distance_to_look_target_m','tray_reaction_x_deg','washer_x_rotation_when_at_rest_deg','hand_state','planned_caption','source'])
    for frame in range(FRAMES):
        t=frame/FPS
        z,v,state=pos_and_velocity(frame)
        camera_distance=2.4-0.12*smoothstep(t/3.0)
        since_impact=(frame-F_RELEASE)/FPS-T_IMPACT
        reaction=0.0 if since_impact<0 else 0.9*math.exp(-since_impact/0.2)*math.sin(2*math.pi*since_impact/0.22)
        hand='holding' if frame<8 else ('opening and retracting' if frame<18 else 'out of action')
        text='A SMALL FALL' if frame<30 else ('IMPACT + BOUNCE' if frame<90 else 'WATCH THE MOTION')
        washer_rotation = reaction if state.startswith('rest') else 0.0
        w.writerow([frame,f'{t:.4f}',f'{z:.5f}',f'{v:.5f}',state,f'{camera_distance:.5f}',f'{reaction:.4f}',f'{washer_rotation:.4f}',hand,text,'proposed original demonstration'])
print(f'Wrote {FRAMES} planned frames to {out}')
print(f'continuous impact {F_RELEASE/FPS+T_IMPACT:.5f}s, first rebound height {V_BOUNCE**2/(2*G):.5f}m')
