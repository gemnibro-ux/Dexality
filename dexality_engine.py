import dexality_ascii
import dexality_virtual_stdin

class VirtualMachine:
    def __init__(self):
        self.memory = {}
        self.flags = {"ZF": 0, "SF": 0}
        self.bytes = 6000
        self.pc = 0
        self.running = True
        self.output = ""
        self.registers = {'DUN1': 0, 'DUN2': 0, 'DUN3': 0, 'DUN4': 0, 'DCN': 0, 'DSN': self.pc}

    def reset(self):
        self.memory = {}
        self.flags = {"ZF": 0, "SF": 0}
        self.bytes = 6000 
        self.pc = 0
        self.running = True
        self.output = ""
        self.registers = {'DUN1': 0, 'DUN2': 0, 'DUN3': 0, 'DUN4': 0, 'DCN': 0, 'DSN': self.pc}

    def execute(self, instructions, bytes_label):
        self.reset()
        lines = instructions.strip().split('\n')
        while self.running and self.pc < len(lines):
            instr = lines[self.pc].strip().split()
            if not instr:
                self.pc += 1
                continue
            
            cmd = instr[0]
            args = instr[1:]

            try:
                match cmd:
                    case "add":
                        reg1, reg2 = args
                        self.registers[reg1] += self.registers[reg2]
                    case "sub":
                        reg1, reg2 = args
                        self.registers[reg1] -= self.registers[reg2]
                    case "mul":
                        reg1, reg2 = args
                        self.registers[reg1] *= self.registers[reg2]
                    case "div":
                        reg1, reg2 = args
                        self.registers[reg1] /= self.registers[reg2]
                    case "msg":
                        code, obj = args
                        if code == "prt":
                            self.output += f"{self.memory[obj].replace("_", " ")}\n"

                    case "io":
                        self.output += dexality_virtual_stdin.get_text()

                    case "rec":
                        cell = args[0]
                        self.memory[cell] = dexality_virtual_stdin.get_text()

                    case "move":
                        obj, val = args
                        if val is not self.registers:
                            self.registers[obj] = int(val)
                        elif val is self.registers:
                            self.registers[obj] = self.registers[val]
                        else:
                            self.output += f"ERROR: check move command in {self.pc + 1}"
                            self.running = False

                    case "trls":
                        obj, val = args

                        if val in self.registers:
                            self.memory[obj] = str(self.registers[val])
                        else:
                            self.output += f"ERROR: check trls command in {self.pc + 1}"
                            self.running = False
                        
                    case "halt":
                        self.running = False

                    case "cell":
                        cell, val = args
                        self.memory[cell] = val
                        self.bytes -= len(val)

                    case "corcell":
                        self.bytes += len(val)
                        cell, val = args
                        self.memory[cell] = val
                        self.bytes -= len(cell)

                        if cell not in self.memory:
                            self.output += f"Oops, the element not in the memory - {cell}:\n\t- Please, check, good writed element name"
                            self.running = False

                    case "delcell":
                        cell = args[0]
                        self.memory.pop(self.memory[cell])

                    case "cleancell":
                        cell = args[0]
                        self.memory[cell] = ""

                    case "byte":
                        char = args[0]
                        self.output += dexality_ascii.get_symbol(char)
                        self.bytes -=  len(dexality_ascii.get_symbol(char))

                self.flags["ZF"] = 1
        
            except Exception as e:
                self.output += f"The line error corrupted the emulator, line {self.pc + 1}, error: {e}\n"
                self.running = False,
                self.flags["ZF"] = 0

            self.pc += 1

        bytes_label.config(text=f"Осталось: {self.bytes} байтов")
        return self.output, self.registers
