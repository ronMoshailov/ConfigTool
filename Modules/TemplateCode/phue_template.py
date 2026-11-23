from Modules.Constants.enums import TransitionState


def get_nta_phue(phue_name: str, transitions: list[dict], junction_number: int):
    nta_stage_template = """
package nta00;

import vt.*;
import special.InterStage;

public class PhueImageOutImageIn extends InterStage {
	private static Tk1 _tk;

	public PhueImageOutImageIn(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
// write on/off here
	
	
	
//		_tk.pa.TurnOff (0);
//		_tk.pc.TurnOff (3);
		
//		_tk.k1.TurnOn  (8);
//		_tk.Bd.TurnOn  (5);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}

		return KEINE_UMSCHALTUNG;
	}
}

"""
    code = nta_stage_template.replace("nta00", f"nta{junction_number}")  #
    code = code.replace("PhueImageOutImageIn", f"Phue{phue_name}")

    off_list = []
    on_list = []

    for t in transitions:
        if t["state"] == TransitionState.OFF:
            off_list.append(t)
        else:
            on_list.append(t)

    lines = ""
    for t in off_list:
        lines += "\t\t_tk."
        lines += f"{t['move']}.TurnOff ({t['duration']});\n"
    lines += "\n"
    for t in on_list:
        lines += "\t\t_tk."
        lines += f"{t['move']}.TurnOn ({t['duration']});\n"

    code = code.replace("// write on/off here", lines)  #

    return code
