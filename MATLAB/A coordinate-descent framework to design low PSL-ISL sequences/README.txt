# Coordinate-Descent Framework to Design Low PSL/ISL Sequences

This repository contains MATLAB code designed to implement the coordinate-descent framework for designing low Peak-to-Sidelobe (PSL) and Inter-Sidelobe (ISL) sequences. The methods are described in the paper:

**M. Alaee-Kerahroodi, A. Aubry, A. De Maio, M. M. Naghsh, and M. Modarres-Hashemi, "A Coordinate-Descent Framework to Design Low PSL/ISL Sequences,"** *IEEE Transactions on Signal Processing*, vol. 65, no. 22, pp. 5942–5956, 2017. DOI: [10.1109/TSP.2017.2723354](https://doi.org/10.1109/TSP.2017.2723354).

## 🚀 Overview

The code implements algorithms for designing sequences with low PSL and ISL, which are critical for radar and communication systems. The main functions are:

- **`cpm.m`**: Designs constant modulus sequences.
- **`lpCPM.m`**: Initializes continuous phase for PSL minimization.
- **`dpm.m`**: Designs discrete phase sequences, including binary sequences.
- **`lpDPM.m`**: Initializes discrete phase for PSL minimization, including binary sequences.

## 📊 Reproducing the Figures

To reproduce the figures reported in the paper, you can run the script **`FigTSP2017.m`**.

This script generates the figures presented in the paper and demonstrates the effectiveness of the coordinate-descent framework.

### Paper Citation:
If you use this code in your work, please cite the following paper:

```bibtex
@article{alaee2017coordinate,
  title={A Coordinate-Descent Framework to Design Low PSL/ISL Sequences},
  author={Alaee-Kerahroodi, Mohammad and Aubry, Augusto and De Maio, Antonio and Naghsh, Mohammad Mahdi and Modarres-Hashemi, Mahmoud},
  journal={IEEE Transactions on Signal Processing},
  volume={65},
  number={22},
  pages={5942--5956},
  year={2017},
  publisher={IEEE},
  doi={10.1109/TSP.2017.2723354}
}


## Licence

These materials are covered by the repository-level `LICENSE` file: RadarMIMO Academic and Research Licence, Version 1.0. Please retain the licence and the project-specific attribution notices when using or redistributing the materials.

⚙️ Requirements
To use this code, you will need:

MATLAB: Code is written for MATLAB and should work in standard MATLAB environments.
MATLAB Toolboxes: Ensure you have the Signal Processing Toolbox for certain operations.
📞 Contact
For any questions or support, feel free to reach out:

📧 Email: info@radarmimo.com
📧 Email: mohammad.alaee@uni.lu
📧 Email: mmalaee@yahoo.com
🔗 Website and Resources
🌐 Website: https://radarmimo.com/