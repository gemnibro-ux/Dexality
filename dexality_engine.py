import gc
import dvsc

class VirtualMachine:
    def __init__(self):
        self.memory = {}
        self.flags = {"CUF": False}
        self.functions = {}
        self.bytes = 6000
        self.pc = 0
        self.running = True
        self.output = ""
        self.registers = {'DUN1': 0, 'DUN2': 0, 'DUN3': 0, 'DUN4': 0, 'DCN': 0, 'DSN': 0}

    def reset(self):
        self.memory = {}
        self.flags = {"CUF": False}
        self.functions = {}
        self.bytes = 6000
        self.pc = 0
        self.running = True
        self.output = ""
        self.registers = {'DUN1': 0, 'DUN2': 0, 'DUN3': 0, 'DUN4': 0, 'DCN': 0, 'DSN': 0}

    def raise_code(self, text):
        self.output += f"ERROR: {text}"
        self.running = False

    def execute(self, instructions):
        self.reset()
        lines = instructions.strip().split('\n')
        while self.running and self.pc < len(lines):
            instr = lines[self.pc].strip().split()
            gc.disable()
            if not instr:
                self.pc += 1
                continue
            if instr == ";":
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
                        if code == "cell":
                            self.output += f"{self.memory[obj]}\n"
                        elif code == "reg":
                            self.output += str(self.registers[obj]) + "\n"
                    case "move":
                        reg, val = args
                        if val not in self.registers:
                            self.registers[reg] = int(val)
                        else:
                            self.registers[reg] = self.registers[val]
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
                    case "cleancell":
                        cell = args[0]
                        self.memory[cell] = ""

                    case "delcell":
                        cell = args[0]
                        self.memory.pop(cell)

                    case "jmp":
                        line = int(args[0])
                        self.pc = line + 1

                    case "beep":
                        dvsc.beep(590, 1.0, 46000)

                    case "file":
                        pass

                    case "count":
                        self.flags["CUF"] = True

                    case "plscount":
                        if self.flags["CUF"] == True:
                            self.registers["DCN"] += 1

                    case "mnscount":
                        if self.flags["CUF"] == True:
                            self.registers["DCN"] -= 1


                self.registers["DSN"] += self.pc

            except Exception as e:
                self.output += f"The line error corrupted an emulator, line {self.pc + 1}, error:\n\t"
                if type(e).__name__ == "KeyError":
                    self.raise_code("absent memory cell or register")
                
                self.running = False

            self.pc += 1

        return self.output