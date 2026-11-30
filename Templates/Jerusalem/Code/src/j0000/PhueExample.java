// package j0000;
//
// import vt.*;
// import special.InterStage;
//
// public class PhueA_B extends InterStage {
// 	private static Tk1 _tk;
//
// 	public PhueA_B(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
// 		super(tk, name, laenge, quelle, ziel);
// 		_tk = tk;
// 	}
//
// 	public Phase phasenFunktion() {
// 		_tk.k3.TurnOff (0);
// 		_tk.pc.TurnOff (2);
// 		_tk.Bc.TurnOff (5);
//
// 		_tk.k7.TurnOn (10);
// 		_tk.pb.TurnOn  (7);
// 		_tk.pd.TurnOn  (5);
// 		_tk.Bb.TurnOn  (7);
//
// 		if (isTargetStageBuilt()) {
// 			_tk.lenPhue = this.getPhasenZeit();
// 			this.entfernen();
// 		}
//
// 		return KEINE_UMSCHALTUNG;
// 	}
// }